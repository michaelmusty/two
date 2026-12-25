"""Run the three PARI stages serially in a private Linux working directory."""

import argparse
import fcntl
import hashlib
import json
import os
import resource
import shutil
import signal
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

GIB = 1 << 30
INPUT = "c476956fe08bdce0b8284e5c1f5d5f8c850d17585be4ca419b7543b2775a2218"
GP_SCRIPT = Path(__file__).resolve().with_name("stage.gp")
STAGES = ("order", "polredbest", "polredabs")


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def save(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    tmp.replace(path)


def prepare(test):
    if test:
        return "test", "n0=4; D0=-2048; U=x^2; V=2; H=x^4-8;\n"
    src = Path("centered.json")
    if digest(src) != INPUT:
        raise ValueError("Expected the published centered pass-eight input")
    obj = json.loads(src.read_text())

    def pol(name):
        return "Polrev([" + ",".join(str(int(c)) for c in obj[name]) + "])"

    return INPUT, (
        "n0=514; D0=2^2913;\n" + f"H={pol('coefficients')};\nU={pol('u')};\nV={pol('v')};\n"
    )


def pressure():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:") and int(line.split()[1]) < 12 * 1024**2:
            return "memory guard"
    if shutil.disk_usage(".").free < 20 * GIB:
        return "space guard"
    return None


def monitor(proc, work, info):
    (work / "usage.jsonl").touch()
    start = time.monotonic()
    deadline = start + info["limit_s"]
    ticks = os.sysconf("SC_CLK_TCK")
    next_sample = start
    while True:
        pid, status, usage = os.wait4(proc.pid, os.WNOHANG)
        now = time.monotonic()
        info["wall_s"] = round(now - start, 2)
        if pid:
            proc.returncode = os.waitstatus_to_exitcode(status)
            info.update(
                exit=proc.returncode,
                maxrss_kib=usage.ru_maxrss,
                cpu_s=round(usage.ru_utime + usage.ru_stime, 2),
            )
            return
        if now >= next_sample:
            fields = {}
            stats = Path(f"/proc/{proc.pid}")
            for line in (stats / "status").read_text().splitlines():
                key = line.split(":")[0]
                if key in ("VmRSS", "VmHWM", "VmSize", "VmSwap", "Threads"):
                    fields[key] = int(line.split()[1])
            # Fields 14 and 15 count CPU ticks across the process's threads.
            procstat = (stats / "stat").read_text().rsplit(")", 1)[1].split()
            fields["cpu_s"] = sum(map(int, procstat[11:13])) / ticks
            sample = dict(utc=utc(), elapsed=info["wall_s"], **fields)
            with (work / "usage.jsonl").open("a") as out:
                print(json.dumps(sample), file=out)
            next_sample = now + 60
        guard = pressure()
        if "stop" not in info and (guard or now >= deadline):
            info["stop"] = guard or "timeout"
            print(utc(), info["stage"], info["stop"], flush=True)
            os.killpg(proc.pid, signal.SIGTERM)
            deadline = now + 15
        elif "stop" in info and now >= deadline:
            os.killpg(proc.pid, signal.SIGKILL)
        time.sleep(min(0.1 if now - start < 1 else 3, max(0.05, deadline - now)))


def run(stage, lock, key, gp_input, basis, *, profile=None):
    if profile and stage != "polredbest":
        raise ValueError("The 72-hour profile is for the single polredbest retry")
    work = Path(tempfile.mkdtemp(dir=".", prefix=stage + ".")).resolve()
    (work / "input.gp").write_text(gp_input)
    if basis is not None:
        (work / "basis.bin").symlink_to(Path("..") / basis)
    threads = 4 if stage == "order" else 1
    stack = (64 if stage == "order" else 76) * GIB
    cmd = [
        "prlimit",
        f"--as={79 * GIB}",
        "--core=0",
        "--",
        "stdbuf",
        "-oL",
        "-eL",
        os.environ.get("GP", "gp"),
        "-fq",
        "-s",
        "256M",
        "-D",
        "recover=0",
        "-D",
        f"parisizemax={stack}",
        "-D",
        f"nbthreads={threads}",
        "-D",
        "threadsizemax=1G",
        str(GP_SCRIPT),
    ]
    env = dict(
        os.environ,
        STAGE=stage,
        USE_BASIS=str(int(basis is not None)),
        MALLOC_ARENA_MAX="2",
        OPENBLAS_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
    )
    info = {
        "stage": stage,
        "work": work.name,
        "started": utc(),
        "input": key,
        "basis": str(basis) if basis else None,
        "limit_s": 7200 if stage == "order" else (72 if profile else 24) * 3600,
        "command": cmd,
        "script_sha256": digest(GP_SCRIPT),
        "driver_sha256": digest(Path(__file__)),
    }
    if profile:
        info["profile"] = profile
    log = work / "run.log"
    with (
        log.open("xb") as out,
        subprocess.Popen(
            cmd,
            cwd=work,
            env=env,
            start_new_session=True,
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=subprocess.STDOUT,
            pass_fds=(lock.fileno(),),
        ) as proc,
    ):
        info["pid"] = proc.pid
        print(utc(), stage, work.name, proc.pid, flush=True)
        try:
            save(Path("active.json"), info)
            monitor(proc, work, info)
        except BaseException:
            if proc.returncode is None:
                proc.kill()
            raise
    marker = b"ORDER SAVED" if stage == "order" else b"MAP VERIFIED"
    names = ["basis.bin"] if stage == "order" else ["candidate.bin", "polynomial.gp"]
    with log.open("rb") as stream:
        complete = any(line.strip() == marker for line in stream)
    info["finished"] = utc()
    files = [n for n in names if (work / n).is_file()]
    info["verified"] = bool(
        info["exit"] == 0 and not info.get("stop") and complete and files == names
    )
    info["sha256"] = {n: digest(work / n) for n in files + ["run.log", "usage.jsonl"]}
    save(work / "receipt.json", info)
    if info.get("stop") not in ("memory guard", "space guard"):
        save(Path(stage + ".json"), info)
    Path("active.json").unlink()
    print(
        utc(),
        stage,
        "verified" if info["verified"] else "incomplete",
        info["wall_s"],
        info.get("stop", info["exit"]),
        flush=True,
    )
    if info.get("stop") in ("memory guard", "space guard"):
        raise SystemExit("Check resources before resuming")
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="quartic in a separate empty directory")
    parser.add_argument("--order-only", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    key, gp_input = prepare(args.test)
    soft, _hard = resource.getrlimit(resource.RLIMIT_CPU)
    if not args.test and soft != resource.RLIM_INFINITY and soft < 90000:
        raise SystemExit("Launch with a longer inherited CPU limit")
    resource.setrlimit(resource.RLIMIT_AS, (GIB, resource.getrlimit(resource.RLIMIT_AS)[1]))
    with Path("run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        basis = None
        for stage in STAGES:
            if args.order_only and stage != "order":
                break
            receipt = Path(stage + ".json")
            if receipt.exists():
                info = json.loads(receipt.read_text())
                if info["input"] != key or info["stage"] != stage:
                    raise ValueError("Unrelated receipt in working directory")
                print(utc(), "keeping", info["work"], flush=True)
            else:
                if pressure():
                    raise SystemExit("Check resources before starting")
                info = run(stage, lock, key, gp_input, basis)
            if stage == "order" and info["verified"]:
                basis = Path(info["work"]) / "basis.bin"
                if digest(basis) != info["sha256"]["basis.bin"]:
                    raise ValueError("Basis checksum mismatch")
            if args.test and not info["verified"]:
                raise SystemExit("Quartic test failed")
        print(utc(), "queue finished", flush=True)


if __name__ == "__main__":
    main()
