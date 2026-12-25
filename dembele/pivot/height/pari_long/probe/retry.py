"""Run one instrumented polredbest after the stock queue releases its lock."""

import argparse
import fcntl
import json
import os
import resource
import subprocess
import sys
from pathlib import Path

# Copy driver.py and stage.gp into the same private src/ directory.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import driver

QR_WORKERS = 7


def check_prior(folder, key):
    order = json.loads((folder / "order.json").read_text())
    path = folder / order["work"] / "basis.bin"
    if (
        not order["verified"]
        or order["input"] != key
        or driver.digest(path) != order["sha256"]["basis.bin"]
    ):
        raise SystemExit("Expected a verified order for the same input")
    if key != "test":
        for stage in ("polredbest", "polredabs"):
            info = json.loads((folder / (stage + ".json")).read_text())
            log = folder / info["work"] / "run.log"
            if (
                info["stage"] != stage
                or info["input"] != key
                or info["exit"] != 2
                or info.get("stop")
                or "candidate.bin" in info["sha256"]
                or "polynomial.gp" in info["sha256"]
                or driver.digest(log) != info["sha256"]["run.log"]
                or "reduction error e_STACK" not in log.read_text().splitlines()
            ):
                raise SystemExit(f"Review {stage} before running another reduction")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path)
    parser.add_argument(
        "--test", action="store_true", help="use the quartic order in a separate workspace"
    )
    parser.add_argument("--restore", type=Path, help="a trusted roots.bin from this build")
    parser.add_argument("--sha256", help="expected roots hash from the previous run")
    parser.add_argument(
        "--profile", action="store_true",
        help="run the monitored build on restored roots for up to 72 hours",
    )
    args = parser.parse_args()
    if args.profile and not args.restore:
        parser.error("--profile requires --restore and --sha256")
    os.umask(0o077)
    prior = args.prior.resolve(strict=True)
    if prior == Path.cwd():
        raise SystemExit("Use a new workspace")
    cpu = resource.getrlimit(resource.RLIMIT_CPU)[0]
    # RLIMIT_CPU is shared by all the threads of GP, including the QR workers.
    required = (1 + QR_WORKERS) * 72 * 3600 + 3600 if args.profile else 90000
    if not args.test and cpu != resource.RLIM_INFINITY and cpu < required:
        raise SystemExit("Start the detached controller with a sufficient CPU allowance")
    key, text = driver.prepare(args.test)
    resource.setrlimit(resource.RLIMIT_AS, (driver.GIB, resource.getrlimit(resource.RLIMIT_AS)[1]))
    with Path("run.lock").open("a") as lock, (prior / "run.lock").open("r") as prev:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if Path("polredbest.json").exists():
            raise SystemExit("Review the existing result before retrying")
        print(driver.utc(), "waiting for the previous queue to exit", flush=True)
        fcntl.flock(prev, fcntl.LOCK_EX)
        basis = check_prior(prior, key)
        subprocess.run(["sha256sum", "--check", "--quiet", "build.sha256"], check=True)
        lib = Path("build/Olinux-x86_64").resolve()
        os.environ.update(GP=str(lib / "gp-dyn"), LD_LIBRARY_PATH=str(lib), PARI8_MODE="compact")
        for var in (
            "PARI8_RESTORE", "PARI8_SAVE", "PARI8_CHECKPOINT",
            "PARI8_QR", "PARI8_PROGRESS", "PARI8_QR_CHECK",
        ):
            os.environ.pop(var, None)
        profile = None
        if args.profile:
            manifest = Path("build.sha256").read_text().splitlines()
            if not any(line.endswith("  src/qr.inc") for line in manifest):
                raise SystemExit("Build with --profile first")
            os.environ.update(PARI8_PROGRESS="1", PARI8_QR=str(QR_WORKERS))
            profile = dict(
                max_qr_workers=QR_WORKERS,
                roots_sha256=args.sha256,
                basis_sha256=driver.digest(basis),
                library_sha256=driver.digest(lib / "libpari.so"),
                cpu_limit_s=cpu,
            )
        if args.restore:
            if args.sha256 != driver.digest(args.restore):
                raise SystemExit("Missing or invalid root checksum")
            os.environ["PARI8_RESTORE"] = str(args.restore.resolve())
        else:
            os.environ["PARI8_CHECKPOINT"] = "1"
        if driver.pressure():
            raise SystemExit("Resource guard active")
        print(driver.utc(), "compact build", driver.digest(lib / "libpari.so"), flush=True)
        info = driver.run("polredbest", lock, key, text, basis, profile=profile)
        roots = Path(info["work"]) / "roots.bin"
        if roots.exists():
            print(driver.utc(), "roots.bin", driver.digest(roots), flush=True)
        print(driver.utc(), "trial finished", flush=True)
        if args.test and not info["verified"]:
            raise SystemExit("Test failed")


if __name__ == "__main__":
    main()
