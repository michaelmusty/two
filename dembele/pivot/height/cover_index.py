"""Reconstruct two candidate cover indices on Châtelet. See cover.md."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
import subprocess
import tempfile

from cover_screen import HERE, PIVOT, program

OUT = PIVOT / "results/height/cover"
RING = "852342193dea00ab49417e3c38a4f3f5c7a511c0783d13be0b8ee8b0c3018498"


def primes():
    ps = []
    for n in range(2**24-1, 2**23, -2):
        if all(n % d for d in range(3, isqrt(n)+1, 2)):
            ps.append(n)
            if len(ps) == 324:
                return ps
    raise ValueError("Not enough sample primes")


def magma(work, src, **kw):
    env = dict(os.environ, **{k: str(v) for k, v in kw.items()})
    proc = subprocess.run(["magma", "-b"], cwd=work, input=src, env=env,
                          capture_output=True, timeout=1800)
    log = proc.stdout.decode()
    if proc.returncode or proc.stderr or not log.rstrip().endswith("DONE|PROJECT"):
        raise RuntimeError(kw, log[-900:], proc.stderr[-300:])
    return log


def samples(work, ring, jobs, ps):
    assert sha256(ring.read_bytes()).hexdigest() == RING
    source = program().decode().split("// m = 0 for A")[0]
    src = (source + (HERE / "cover_project.m").read_text()).encode()
    with tempfile.TemporaryDirectory() as tmp:
        model = Path(tmp)
        for name, path in [("exact_lists.m", PIVOT / "exact_lists.m"),
                           ("cx_in.m", PIVOT / "results/canonical_cubic_exact.m"),
                           ("ci_N.m", PIVOT / "results/cubic_contents.m"),
                           ("good.m", PIVOT / "results/C_model_good_at_odd_primes.m"),
                           ("g.m", OUT / "g.m"), ("ring4.m", ring)]:
            (model/name).symlink_to(path.resolve())

        def evaluate(p):
            path = work / f"rows-{p}.txt"
            if not path.exists():
                data = []
                for line in magma(model, src, P=p, T=1081, SEED=41).splitlines():
                    if line.startswith("ROW|"):
                        _, pp, m, text = line.split("|")
                        assert int(pp) == p and int(m) == len(data)
                        data.append(json.loads(text))
                assert len(data) == 2 and all(len(v) == 89*105 for v in data)
                tmpfile = path.with_suffix(".tmp")
                tmpfile.write_text(" ".join(str(x) for row in data for x in row)+"\n")
                tmpfile.replace(path)
            raw = path.read_bytes()
            nums = raw.split()
            assert len(nums) == 2*89*105 and all(0 <= int(x) < p for x in nums)
            return sha256(raw).hexdigest()

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            hashes = []
            for i, digest in enumerate(pool.map(evaluate, ps), 1):
                hashes.append(digest)
                if i % 20 == 0 or i == len(ps):
                    print("Checked", i, "of", len(ps), "samples", flush=True)
    return sha256("".join(hashes).encode()).hexdigest()


def recover(work, jobs):
    src = (HERE / "cover_lift.m").read_bytes()

    def row(i):
        log = magma(work, src, PART=i)
        for line in log.splitlines():
            if line.startswith("MATCH|"):
                print(line, flush=True)

    with ThreadPoolExecutor(max_workers=min(3, jobs)) as pool:
        list(pool.map(row, [1, 2, 3]))
    log = magma(work, src, PART=0)
    indices = [int(line.split("|")[1], 16) for line in log.splitlines()
               if line.startswith("INDEX|")]
    base, a, c = indices
    assert a == base * 2**38 * 3**18 * 2459 * 14423 * 5620469
    assert c == base * 2**62 * 3**16 * 7 * 415368206653591
    return [hex(x) for x in indices]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("ring", type=Path, help="script 37 at DMAX=4 in the odd-prime model")
    ap.add_argument("work", type=Path, help="dedicated directory for restartable samples")
    ap.add_argument("--jobs", type=int, default=8, choices=range(1, 17))
    ap.add_argument("--samples-only", action="store_true")
    args = ap.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    ps = primes()
    (work/"primes.txt").write_text(" ".join(map(str, ps))+"\n")
    digest = samples(work, args.ring, args.jobs, ps)
    print("Sample digest", digest, flush=True)
    if not args.samples_only:
        values = recover(work, args.jobs)
        result = dict(samples_sha256=digest, common=values[0], A=values[1], C=values[2])
        (work/"indices.json").write_text(json.dumps(result, indent=2)+"\n")
        assert result == json.loads((OUT/"indices.json").read_text())
        print("All three indices match.")
