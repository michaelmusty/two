"""Screen two base points for the trace-free theta condition on Y. Python 3."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PIVOT = HERE.parent
PRIMES = (7, 29, 31, 673, 701, 2459, 3023, 3821, 14423, 1783867, 5620469)


def program():
    s = (PIVOT / "41_sqrt_discriminant.m").read_text()
    assert sha256(s.encode()).hexdigest() == "ea034c33be1eb8ec56caacc6c093fc3472c1ec74f6dd54605af1f7cb3b772bc8"
    # Keep the original local parameter, Newton step and forms. Delay
    # division by contents until after the series have been evaluated.
    prefix = r"""
SetQuitOnError(true); SetColumns(0);
p := StringToInteger(GetEnv("P"));
assert p gt 3 and IsPrime(p);
SetSeed(StringToInteger(GetEnv("SEED")));
TT := StringToInteger(GetEnv("T"));
assert TT ge 1081;
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
load "g.m";
m := 1+Max(Valuation(ci_NA,p),Valuation(ci_NP,p));
QQ := Rationals(); ZZ := Integers(); k := GF(p);
Zq := m gt 1 select Integers(p^m) else k;
PZ<t> := PolynomialRing(Zq);
"""
    rings = s[s.index("ToQ :="):s.index("Ik := ideal")]
    jets = s[s.index("// ---- series of the coordinates"):s.index("Dl := Tr(")]
    for code in ["F4 *:= ToQ(1/ci_NA);", "F7 *:= ToQ(1/ci_NP);"]:
        assert jets.count(code) == 1
        jets = jets.replace(code, "")
    return (prefix + rings + jets + (HERE / "cover_screen.m").read_text()).encode()


def run(primes, jobs):
    source = program()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, path in [("exact_lists.m", "exact_lists.m"),
                           ("cx_in.m", "results/canonical_cubic_exact.m"),
                           ("ci_N.m", "results/cubic_contents.m"),
                           ("g.m", "results/height/cover/g.m")]:
            (work/name).symlink_to(PIVOT/path)

        def evaluate(p):
            out = []
            for seed, length in [(41, 1081), (273, 1121)]:
                env = dict(os.environ, P=str(p), SEED=str(seed), T=str(length))
                proc = subprocess.run(["magma", "-b"], cwd=work, env=env,
                                      input=source, capture_output=True, timeout=300)
                log = proc.stdout.decode()
                if proc.returncode or proc.stderr or not log.rstrip().endswith("DONE|COVER"):
                    raise RuntimeError((p, seed), log[-800:], proc.stderr[-300:])
                rows = [s.split("|") for s in log.splitlines() if s.startswith("COVER|")]
                assert [r[:3] for r in rows] == [["COVER", str(p), x] for x in "AC"]
                out.append([int(c) for row in rows for c in row[3:]])
            assert len(out[0]) == 4 and out[0] == out[1]
            return [p] + out[0]

        print("p A A+K C C+K")
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            for row in pool.map(evaluate, primes):
                print(*row, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=1, choices=range(1, 17))
    ap.add_argument("primes", nargs="*", type=int, default=PRIMES)
    args = ap.parse_args()
    run(args.primes, args.jobs)
