"""Check independent cover ranks at the predicted primes, without integer lifts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from math import prod
from pathlib import Path
import tempfile

from survey import HERE, NAMES, OUT, PIVOT, run, summary

# Complete prime factorizations of the cover quotients away from 2 and 3.
FACTORS = {
    "A": [2459, 14423, 5620469],
    "As": [7, 199, 821, 9844893685717],
    "B": [5, 5, 72002351039270824642315381],
    "Bs": [1013, 1933, 195511, 1973627, 183239244388102043],
    "C": [7, 415368206653591],
    "Cs": [5, 457, 3929, 913656384701],
    "D": [43, 1667, 6917652042493244659],
    "Ds": [7, 17, 211, 751, 117899, 1737611],
    "F": [13, 17, 1937581862135347],
    "Fs": [7, 13, 1744689064188263],
    "G": [5, 5, 11, 15787, 4071797, 426676361759],
    "Gs": [619787461, 29709092929, 846651903543547],
    "H": [13, 20347314844132272286331],
    "Hs": [269, 19570933, 1538874721, 1237335917383],
}
PRIMES = sorted([31, 673, 2459, 14423] + [max(FACTORS[k]) for k in NAMES])


def direct_source():
    from cover_screen import program
    pre = program().decode().split('// Represent H^0(n Z')[0]
    sample = (HERE/'survey_project.m').read_text()
    pre += '\nY4 := K[4];\n' + sample[sample.index('q := Pick(Z);'):sample.index('// The image in 4K')]
    pre += sample[sample.index('function MinusB'):sample.index('function Conditions')]
    pre += (HERE/"survey_direct.m").read_text()
    pre += sample[sample.index('points := ['):sample.index('        H := Conditions(')]
    return pre + r'''        printf "TEST|%o|%o|%o\n",p,name,Direct(3+d,4+a,1+b,12+j);
    end for;
end for;
print "DONE|SURVEY";
quit;
'''


def check(logs, scores):
    assert len(set(PRIMES)) == 18
    for name in NAMES:
        assert prod(FACTORS[name]) == scores[name][2]
    rows = ["p common "+" ".join(NAMES)]
    for p, log in zip(PRIMES, logs, strict=True):
        assert log[-1] == "DONE|SURVEY"
        assert f"COMMON|{p}|105" in log
        expected = [89-int(p in FACTORS[k]) for k in NAMES]
        assert [line for line in log if line.startswith("TEST|")] == [
            f"TEST|{p}|{name}|{r}" for name, r in zip(NAMES, expected)]
        rows.append(f"{p} 105 "+" ".join(map(str, expected)))
    return "\n".join(rows)+"\n"


def replay(jobs, scores):
    factors = sorted({p for v in FACTORS.values() for p in v})
    prog = "SetQuitOnError(true);\nassert &and[IsPrime(p) : p in "+str(factors)+"];\n"+direct_source()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, path in [("exact_lists.m", "exact_lists.m"),
                           ("cx_in.m", "results/canonical_cubic_exact.m"),
                           ("ci_N.m", "results/cubic_contents.m"),
                           ("g.m", "results/height/cover/g.m")]:
            (work/name).symlink_to(PIVOT/path)

        def single(p):
            log = run(work, prog, "DONE|SURVEY", P=p, T=1081, SEED=74)
            print("Checked", p, flush=True)
            return log

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            return check(pool.map(single, PRIMES), scores)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4, choices=range(1, 17))
    args = ap.parse_args()
    scores = summary(json.loads((OUT/"indices.json").read_text()))
    assert replay(args.jobs, scores) == (OUT/"direct.txt").read_text()
    print("All independent rank tests passed.")
