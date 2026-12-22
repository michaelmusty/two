"""Check the two candidate evaluation points at 3, with controls at 2, 7 and 29."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import gzip
import json
from math import prod
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PIVOT = HERE.parent
OUT = PIVOT / "results/height/local"
MODULI = {3: (16, 21), 2: (24, 29), 7: (5, 7), 29: (5, 7)}
MODULUS = prod(p**b for p, (_, b) in MODULI.items())


def reduce_lifts(folder):
    """Discard all digits above those needed in the second pass."""
    lines = []
    for j in [1, 2]:
        for i, r in enumerate((20, 40, 29), 1):
            f = folder / f"lift-{i}-{j}.txt"
            entries = f.read_text().split()
            assert len(entries) == r * 105
            lines.append(" ".join(str(int(x) % MODULUS) for x in entries))
    return ("\n".join(lines) + "\n").encode()


def run(work, file, done, **env):
    res = subprocess.run(["magma", "-b", str(HERE/file)], cwd=work, capture_output=True,
                         env=dict(os.environ, **{k: str(v) for k, v in env.items()}),
                         text=True, timeout=600)
    if res.returncode or res.stderr or not res.stdout.rstrip().endswith("DONE|"+done):
        raise RuntimeError(file, env, res.stdout[-1000:], res.stderr[-400:])
    return res.stdout.splitlines()


def one(work, p, j):
    rows = []
    for line in run(work, "local_pencil.m", "LOCAL", P=p, N=MODULI[p][j], SEED=(387, 392)[j]):
        fields = line.split("|")
        if fields[0] == "BASE":
            assert int(fields[1]) == p
            rows.append([p, fields[2], json.loads(fields[3])])
        if fields[0] == "PENCIL":
            assert int(fields[1]) == p and fields[2] == rows[-1][1]
            rows[-1].append([int(fields[3])] + [json.loads(x) for x in fields[4:]])
    assert [r[1] for r in rows] == ["A", "C"]
    for r in rows:
        assert [x[0] for x in r[3:]] == ([0, 1, 2] if p == 3 else [0])
    return rows


def check(ring, raw, jobs):
    assert sha256(ring.read_bytes()).hexdigest() == "852342193dea00ab49417e3c38a4f3f5c7a511c0783d13be0b8ee8b0c3018498"
    assert sha256((PIVOT/"results/C_model_good_at_odd_primes.m").read_bytes()).hexdigest() == "d8395d592c485e86e3217fa254b2edaf54a20d33e06fef9bcde5fe54b752ecc4"
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work/"ring4.m").symlink_to(ring.resolve())
        (work/"exact_lists.m").symlink_to(PIVOT/"results/C_model_good_at_odd_primes.m")
        refs = work/"refs"
        refs.mkdir()
        assert len(raw.splitlines()) == 6
        for i, row in enumerate(raw.splitlines()):
            assert len(row.split()) == (20, 40, 29)[i % 3] * 105
            (refs/f"lift-{1+i%3}-{1+i//3}.txt").write_bytes(row+b"\n")
        assert "No canonical section through 3B modulo 3" in run(work, "local_base.m", "BASE")
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = {(p,j): pool.submit(one, work, p, j) for p in MODULI for j in (0,1)}
            records = []
            for p in MODULI:
                pair = futures[p,0].result()
                assert pair == futures[p,1].result(), (p, pair, futures[p,1].result())
                records.extend(pair)
    return records


def report(rows):
    print("No canonical section through 3B modulo 3")
    print("Matched both precisions and both pencils for all four primes")
    print("Prime point base correction indices loss elementary")
    for p, label, base, *cases in rows:
        for e, vols, loss, elementary in cases:
            print(p, label, base, e, vols, loss, elementary)
    assert rows[0][2] == rows[1][2] == []
    assert rows[0][-1][-1] == [1,1,2,2] and rows[1][-1][-1] == [1,1,1,1]
    a, c = (sum(row[-1][-1]) for row in rows[:2])
    print("At 3 the predicted AA AC CC pole bounds are", 4*a, 2*(a+c), 4*c)
    qa = 7*701*1783867*2459*14423*5620469
    qc = 7**2*29*3023*3821*415368206653591
    x, y = 3**(4*a)*qa**4, 3**(2*(a+c))*(qa*qc)**2
    assert 4*y < x < 8*y
    print("AC/AA for the proposed scales away from 2", f"{y/x:.8f}")
    print("Last AC exponent of 2 with smaller scale than D193", 33)
    for e in (31, 33, 34):
        t = (569*(2**31*x) - 309*(2**e*y)) % 673
        print("AA minus AC with exponent", e, "fixed-line difference modulo 673", t)
        assert t


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ring", type=Path, help="ring4.m from the cover replay")
    parser.add_argument("--lifts", type=Path, help="also compare the six original lifted matrices")
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=4)
    args = parser.parse_args()
    raw = gzip.decompress((OUT/"rows.txt.gz").read_bytes())
    if args.lifts is not None:
        assert reduce_lifts(args.lifts) == raw
    report(check(args.ring, raw, args.jobs))
