"""Mirror diagnostics and completed PARI files from the private CoCalc project."""

import argparse
import base64
import fcntl
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

from driver import GIB, INPUT, STAGES, digest, save, utc

PIVOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PIVOT.parents[1]))
CHUNK = 1 << 20
FILES = {"run.log", "usage.jsonl", "polynomial.gp", "basis.bin", "candidate.bin"}
SNAPSHOT = r"""
import json
from pathlib import Path
def tail(path):
    with path.open("rb") as f:
        f.seek(max(0, path.stat().st_size - 32768))
        return f.read().decode(errors="replace")
out = {"controller":tail(Path("controller.log")), "receipts":{}}
observer = Path("polredbest-observe.jsonl")
if observer.is_file():
    out["observer"] = tail(observer)
for stage in ("order", "polredbest", "polredabs"):
    path = Path(stage + ".json")
    if path.exists():
        out["receipts"][stage] = json.loads(path.read_text())
try:
    active = json.loads(Path("active.json").read_text())
except FileNotFoundError:
    pass
else:
    work = Path(active["work"])
    out.update(active=active, log=tail(work/"run.log"), usage=tail(work/"usage.jsonl"))
print(json.dumps(out))
"""


def fetch(folder, command):
    from remote_magma.cocalc import env, rexec

    result = rexec(env(), f"cd two_remote_magma/paper_reduce/{folder} && " + command)
    if result.get("exit_code") != 0:
        raise RuntimeError("Remote read failed")
    return result["stdout"]


def transfer(folder, dest, rel, checksum):
    target = dest / rel
    if target.exists() and digest(target) == checksum:
        return
    part = target.with_suffix(target.suffix + ".part")
    size = int(fetch(folder, "stat -c %s " + rel))
    if size > 2 * GIB or shutil.disk_usage(dest).free < size + 15 * GIB:
        raise OSError("Check space before downloading " + rel)
    with part.open("ab") as stream:
        while stream.tell() < size:
            start = stream.tell()
            count = min(CHUNK, size - start)
            block = fetch(
                folder,
                f"dd if={rel} bs=1M iflag=skip_bytes,count_bytes skip={start} count={count} status=none | base64 -w0",
            )
            data = base64.b64decode(block.strip(), validate=True)
            if len(data) != count:
                raise RuntimeError("Short read for " + rel)
            stream.write(data)
    if digest(part) != checksum:
        part.unlink()
        raise RuntimeError("Bad checksum for " + rel)
    part.replace(target)
    print(utc(), "copied", rel, size, flush=True)


def copy_roots(folder, dest, info):
    """The private build atomically renames the completed file to roots.bin."""
    work = info["work"]
    if not re.fullmatch(r"polredbest\.[a-z0-9_]{8}", work):
        raise ValueError("Unexpected roots directory")
    rel = work + "/roots.bin"
    out = fetch(folder, f"if test -f {rel}; then sha256sum {rel}; fi")
    if not out.strip():
        return
    checksum, name = out.split()
    if name != rel or not re.fullmatch("[0-9a-f]{64}", checksum):
        raise ValueError("Unexpected root checksum")
    (dest / work).mkdir(exist_ok=True)
    transfer(folder, dest, rel, checksum)
    save(dest / work / "roots.json", {"input": info["input"], "sha256": checksum})


def sync(folder, dest, key=INPUT, compact=False):
    state = json.loads(fetch(folder, "python3 -B - <<'PYEND'\n" + SNAPSHOT + "\nPYEND"))
    active = state.get("active", {})
    if active and active["input"] != key:
        raise ValueError("Unexpected active input")
    save(dest / "status.json", state)
    last = next((line for line in reversed(state.get("log", "").splitlines())
                 if line.startswith(("P8 ", "STACK ", "ROOTS "))), "")
    print(utc(), "active", active.get("stage", "idle"), "completed",
          list(state["receipts"]), last, flush=True)
    pending = False
    if compact and active:
        copy_roots(folder, dest, active)
    for stage, info in state["receipts"].items():
        work = info["work"]
        if (
            stage not in STAGES
            or stage != info["stage"]
            or info["input"] != key
            or not re.fullmatch(stage + r"\.[a-z0-9_]{8}", work)
            or not set(info["sha256"]) <= FILES
        ):
            raise ValueError("Invalid receipt")
        (dest / work).mkdir(exist_ok=True)
        if compact:
            copy_roots(folder, dest, info)
        copied = True
        for name, checksum in sorted(
            info["sha256"].items(), key=lambda item: item[0].endswith(".bin")
        ):
            try:
                transfer(folder, dest, work + "/" + name, checksum)
            except (OSError, RuntimeError) as exc:
                print(utc(), "pending", work, name, type(exc).__name__, flush=True)
                copied = False
                pending = True
        if copied:
            save(dest / (stage + ".json"), info)
    if pending:
        raise RuntimeError("Missing files, inspect the copy log")
    return set(state["receipts"]) == ({"polredbest"} if compact else set(STAGES))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", help="run directory name under two_remote_magma/paper_reduce")
    parser.add_argument("--watch", action="store_true")
    parser.add_argument(
        "--compact", action="store_true", help="single retry with a roots checkpoint"
    )
    args = parser.parse_args()
    if not re.fullmatch(r"pari8\.[a-zA-Z0-9]{6}", args.folder):
        parser.error("expected pari8.XXXXXX")
    os.umask(0o077)
    dest = PIVOT / "results" / "height" / "pari8" / "backup" / args.folder
    dest.mkdir(parents=True, exist_ok=True)
    # Leave time to collect the final receipt after a 72-hour run.
    hours = 96 if args.compact else 72
    deadline = time.monotonic() + hours * 3600
    with (dest / "copy.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        while time.monotonic() < deadline:
            try:
                if sync(args.folder, dest, compact=args.compact) or not args.watch:
                    return
            except (OSError, RuntimeError, json.JSONDecodeError) as exc:
                if not args.watch:
                    raise
                print(utc(), "retrying in four minutes", type(exc).__name__, flush=True)
            time.sleep(240)
    raise SystemExit(f"{hours}-hour watch expired")


if __name__ == "__main__":
    main()
