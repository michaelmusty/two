"""Replay the Y line calculation from the three columns modulo 673. Sage Python."""
import argparse
import gzip
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from math import comb

import numpy as np
from sage.all import GF, PolynomialRing, matrix

from mixed_batch import PIVOT, check, chunks, hashes, source
from signs_y import DIGEST
from trace187 import FROB, P, PHI, label, mul, trace, save_once
from worker187 import size
from y_lines import frobenius, line_indices, times

RESULTS = PIVOT / "results"
OUT = RESULTS / "height/mixed673"
NAMES = ["AA", "CC", "AC"]
U, V = 132, 203
k = GF(P)
R = PolynomialRing(k, "X")
F = GF(P**17, "z", modulus=R(PHI))


def compact(directory, archive):
    meta = json.loads((directory / "inputs.json").read_text())
    assert meta == dict(source=sha256(source().encode()).hexdigest(), inputs=hashes())
    records = {}
    for key in chunks():
        i, start, _ = key
        data = json.loads((directory/f"part-{i:02}-{start:03}.json").read_text())
        check(data, key)
        for j, (a, b, vs) in enumerate(data, start):
            assert (i, j) not in records
            records[i, j] = [i, j, a, b, vs]
    assert len(records) == 3855
    rows = [meta] + [records[t] for t in sorted(records)]
    payload = "".join(json.dumps(r, separators=(",", ":"), sort_keys=True)+"\n" for r in rows)
    if archive.exists():
        assert gzip.decompress(archive.read_bytes()).decode() == payload
    else:
        with archive.open("xb") as f:
            f.write(gzip.compress(payload.encode(), mtime=0))


def original():
    path = RESULTS / "theta_d187/values.jsonl.gz"
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    out = {}
    with gzip.open(path, "rt") as f:
        for line in f:
            i, j, a, b, v = json.loads(line)
            assert label(i, j) == [a, b] and (i, j) not in out
            out[i, j] = [x % P for x in v]
    assert len(out) == 3855
    return out


def read(archive):
    old = original()
    seen = set()
    sums = [0, 0, 0]
    table = np.zeros((65536, 3, 17), dtype=np.int64)
    phi = frobenius()
    with gzip.open(archive, "rt") as stream:
        assert json.loads(next(stream)) == dict(source=sha256(source().encode()).hexdigest(),
                                                 inputs=hashes())
        for i in range(16):
            for j in range(1, size(i)+1):
                u, v, a, b, vs = json.loads(next(stream))
                assert (u, v) == (i, j)
                check([[a, b, vs]], (i, j, j))
                aa, cc, ac = vs
                assert aa == old[i, j]
                assert mul(aa, cc, P) == mul(ac, ac, P)
                if (i, j) == (0, 1):
                    log = (RESULTS / "height/functions17/mixed_y.log").read_text()
                    for name, row in zip(NAMES, vs):
                        expected = log.split(f"MIXED|{name}|")[1].splitlines()[0]
                        assert row == json.loads(expected)
                sums = [s+trace(z) for s, z in zip(sums, vs)]
                w = np.array(vs, dtype=np.int64)
                for t in FROB:
                    mask = times(t, a+256*b)
                    assert mask and mask not in seen
                    seen.add(mask)
                    table[mask] = w
                    w = w @ phi % P
                assert np.array_equal(w, vs)
        assert not stream.read()
    assert len(seen) == 65535
    total = table.sum(axis=0) % P
    assert not total[:, 1:].any() and list(total[:, 0]) == [s % P for s in sums]
    assert total[0, 0] == 401
    return table


def original_polynomial():
    blob = (RESULTS / "theta_d191/polynomial257.json").read_bytes()
    assert sha256(blob).hexdigest() == "5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df"
    data = json.loads(blob)
    s = (4*data["scale"]) % P
    assert s and 283**2 % P == 2
    f = []
    for i, row in enumerate(data["coefficients"]):
        a, b, d = (int(t, 16) for t in row)
        f.append(((a+283*b) * pow(d, -1, P) * pow(s, 257-i, P)) % P)
    assert len(f) == 258 and f[-1] == 1
    return s, R(f)


def coordinates(table):
    lines = line_indices(U, V)
    values = table[lines].sum(axis=1) % P
    assert not values[:2, :, 1:].any()
    # Rebuild all 257 sets independently as Frobenius translates of the 17
    # displayed sets. Test the sums over those sets by powering in Sage.
    seen = set()
    out = []
    for i, (labels, row) in enumerate(zip(lines, values)):
        vs = tuple(F(z.tolist()) for z in row)
        start = set(map(int, labels))
        current = start
        for j in range(1 if i < 2 else 17):
            assert len(current) == 255 and not seen.intersection(current)
            seen.update(current)
            got = table[list(current)].sum(axis=0) % P
            assert vs == tuple(F(z.tolist()) for z in got)
            out.append(vs)
            current = {times(2, x) for x in current}
            vs = tuple(z**P for z in vs)
        assert current == start
    assert len(out) == 257 and seen == set(range(1,65536))
    return values, out


def collapse(v):
    assert len(v) == 17 and v[0]**P == v[0] and v[1]**P == v[1]
    return [k(v[0]), k(v[1])] + [c for x in v[2:] for c in x._vector_()]


def powers(x):
    out = [[F.one()]*17]
    for _ in range(257):
        out.append([a*b for a, b in zip(out[-1], x)])
    return out


def describe(seq):
    cols = matrix(k, [collapse(t) for t in seq])
    assert cols[:257].rank() == 257
    h = R(list(cols[:257].solve_left(-cols[257]))) + R.gen()**257
    assert h.is_squarefree()
    assert sorted((t.degree(), int(e)) for t, e in h.factor()) == [(1, 1)]*2+[(17, 1)]*15
    return cols[:257], h


def ranks(triples):
    # Rank of all monomials in AA, CC and AC of total degree <= d.
    cols, ans = [], []
    for d in range(11):
        for a, b in product(range(d+1), repeat=2):
            if a+b <= d:
                cols.append(collapse([x**a*y**b*z**(d-a-b) for x, y, z in triples]))
        assert len(cols) == comb(d+3, 3)
        ans.append(int(matrix(k, cols).rank()))
    return ans


def coefficients(h):
    return [int(c) for c in h.list()]


def collisions(packet, all_values):
    """Check every pair up to simultaneous Frobenius, with repeats allowed."""
    # The difference of the two fixed lines has rank one over the prime field.
    diff = [int(x-y) for x, y in zip(*packet[:2])]
    assert all(diff)
    # For every other pair one member moves. Rotate that member to one
    # of the fifteen stored representatives, keeping the other unrestricted.
    checked = 0
    for v in packet[2:]:
        for w in all_values:
            if w != v:
                assert matrix(k, [(x-y)._vector_() for x, y in zip(v, w)]).rank() == 3
                checked += 1
    assert checked == 15*256
    print("Only the two fixed lines can collide for a nonzero combination.")
    print("Difference in the unscaled columns modulo", P, *diff)
    return diff


def analyze(archive):
    table = read(archive)
    rows, all_values = coordinates(table)
    print("All 3855 original values match D187 and all 3855 products match.")
    print("All 65535 labels covered exactly once on the 257 lines.")
    s, f = original_polynomial()
    packet = [tuple(F(z.tolist()) for z in row) for row in rows]
    assert packet == all_values[:2]+all_values[2::17]
    result = dict(slopes=[U, V], prime=P, modulus=PHI, sqrt2=283,
                  scale_mod_p=s, representatives=rows.tolist(), columns=NAMES)
    columns, polynomials = {}, {}
    for i, name in enumerate(NAMES):
        pts = table[1:, i, :]
        npts = len({x.tobytes() for x in pts})
        nlines = len({t[i] for t in all_values})
        total = int(sum(t[i] for t in all_values))
        print(name, "point values", npts, "distinct line sums", nlines,
              "two fixed sums", *rows[:2, i, 0], "trace", total)
        assert nlines == 257
        scale = s if name == "AA" else 1
        v = [scale*t[i] for t in packet]
        columns[name], h = describe(powers(v))
        polynomials[name] = h
        result[name] = dict(distinct_point_values=npts, distinct_line_sums=nlines,
                            trace=total, polynomial_low_to_high=coefficients(h))
    assert polynomials["AA"] == f
    print("Scaled AA gives the D193 polynomial over the prime with sqrt(2) = 283.")
    X = R.gen()
    for name in ["CC", "AC"]:
        h = polynomials[name]
        y = R(list(columns["AA"].solve_left(columns[name][1])))
        z = R(list(columns[name].solve_left(columns["AA"][1])))
        assert h(y) % f == 0 and f(z) % h == 0
        assert z(y) % f == X and y(z) % h == X
        result[name].update(from_scaled_AA=coefficients(y), to_scaled_AA=coefficients(z))
        print(name, "mutual inverse maps certified in the residue algebras")
    result["fixed_difference"] = collisions(packet, all_values)
    result["ranks"] = ranks(packet)
    print("Ranks through degree ten", *result["ranks"])
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect", type=Path, help="directory of completed Magma batches")
    ap.add_argument("--output", type=Path, default=OUT)
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    archive = args.output/"values.jsonl.gz"
    if args.collect:
        compact(args.collect, archive)
    save_once(args.output/"lines.json", analyze(archive))
