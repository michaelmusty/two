"""Local square classes on Y and the sign calculation for the D188 slopes."""
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

from sage.all import GF, PolynomialRing

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from pairing import gram, mul, powers, rank2
from trace187 import P, PHI, label

DIGEST = "597c6e92a63b67b5d571659868601fbab5f621f8372b1f20f13ebd5cc1513ca8"


def local(path):
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    F = GF(P**17, "u", modulus=PolynomialRing(GF(P), "x")(PHI))
    seen = set()
    squares = fourths = 0
    with gzip.open(path, "rt") as data:
        for line in data:
            k, i, a, b, v = json.loads(line)
            assert label(k, i) == [a, b] and (a, b) not in seen
            seen.add((a, b))
            assert len(v) == 17
            t = F([x % P for x in v]).norm()
            assert t
            squares += int(t**((P-1)//2) == 1)
            fourths += int(t**((P-1)//4) == 1)
    assert len(seen) == squares == 3855 and fourths == 1935
    print("D187 orbits", len(seen), "squares", squares, "fourth powers", fourths)


def hecke(x, y):
    # D190 coordinates for the two slopes 132, 203.
    for _ in range(4):
        y = mul(y, y)
    return (x ^ y) + 256*(mul(132, x) ^ mul(203, y))


def signs():
    beta = gram()
    axes = [1 << j for j in range(8)]
    basis = [(x, 0) for x in axes] + [(0, x) for x in axes]
    assert rank2([hecke(x, y) for x, y in basis]) == 16
    ell = [beta(hecke(1, 0), hecke(0, i)) for i in range(256)]
    assert sum(ell) == 128
    for x, y in basis:
        for z, w in basis:
            assert beta(hecke(x, y), hecke(z, w)) == ell[mul(x, w) ^ mul(y, z)]
    print("The 16 by 16 pairing is ell(det) with ell on the binary basis",
          [ell[i] for i in axes])

    # For a split action the sign on a fixed vector (x,0) would be
    # (-1)^ell(x^2/a). Store the eight signs of each such character as bits.
    group = powers(156, 255)
    inv = {a: group[-i] for i, a in enumerate(group)}
    chars = [0]
    for a in range(1, 256):
        assert mul(a, inv[a]) == 1
        chars.append(sum(ell[mul(mul(x, x), inv[a])] << j
                         for j, x in enumerate(axes)))
    assert len(set(chars)) == 256
    failures = 0
    for a in range(1, 256):
        for b in range(1, 256):
            diff = chars[a] ^ chars[b] ^ chars[a ^ b]
            if not diff:
                continue
            if not failures:
                x = diff & -diff
                print("Nonadditive at masks a, b, x =", a, b, x, "with exponents",
                      [int(bool(chars[k] & x)) for k in (a, b, a ^ b)])
            failures += 1
    assert failures == 255*252
    print("Nonadditive ordered pairs of nonzero parameters", failures)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    local(Path(sys.argv[1]) if len(sys.argv) > 1 else
          PIVOT / "results/theta_d187/values.jsonl.gz")
    signs()
