"""Verify the 2-part of the discriminant from the ninth-pass equation modulo 64."""
import json
from math import comb
from pathlib import Path
import sys

MOD = 64


def factor(f):
    # Lift the factor X^2 at 2 by trial division. The complementary factor
    # (X+1)^512 is coprime to it, so the lift is unique modulo 64.
    for a in range(0, MOD, 2):
        for b in range(0, MOD, 2):
            h = f.copy()
            for j in range(514, 1, -1):
                h[j-1] = (h[j-1] - a*h[j]) % MOD
                h[j-2] = (h[j-2] - b*h[j]) % MOD
            if h[:2] == [0, 0]:
                return [b, a, 1], h[2:]
    raise ValueError("missing Hensel factor")


def exponent(g):
    e = len(g)-1
    assert g[-1] == 1 and all(x % 2 == 0 for x in g[:-1]) and g[0] % 4 == 2
    # In the Eisenstein extension v(2)=e and v(root)=1. Terms of g'
    # have distinct valuations mod e. A zero residue costs at least 6e.
    candidates = []
    for j, c in enumerate(g[1:], 1):
        d = j*c % MOD
        if d:
            v = (d & -d).bit_length()-1
            candidates.append((e*v+j-1, j, d))
    val, index, derivative = min(candidates)
    assert val < 6*e
    print("degree", e, "constant mod 64", g[0], "index", index,
          "derivative coefficient mod 64", derivative, "different exponent", val)
    return val


def main(path):
    f = [int(c) % MOD for c in json.loads(path.read_bytes())["coefficients"]]
    assert len(f) == 515 and f[-1] == 1
    assert [i for i, x in enumerate(f) if x % 2] == [2, 514]
    assert f[0] % 4 == sum(f) % 4 == 2
    u, v = factor(f)
    print("Quadratic factor, constant first", u)
    # Shift the second residue class to zero.
    w = [sum(comb(j, i)*v[j] for j in range(i, 513)) % MOD for i in range(513)]
    a, b = exponent(u), exponent(w)
    assert (a, b) == (3, 2910)
    print("2-adic valuation of the field discriminant", a+b)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main(Path(sys.argv[1]))
