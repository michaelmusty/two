"""Check the norm, reductions at 31 and 3, and sign in Sections 2, 3 and 5.

From the repository root run sage -python -B writeup/explicit-field/check31.py
This small check does not verify the discriminant or the full Galois group.
"""
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, PolynomialRing, ZZ


RESULTS = Path(__file__).resolve().parents[2] / "dembele" / "pivot" / "results"


def read(name, digest):
    raw = (RESULTS / name).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"Unexpected input file {name}")
    return json.loads(raw)["coefficients"]


def main():
    factor = read("theta_d191/polynomial257.json",
                  "5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df")
    norm = read("theta_d193/polynomial514.json",
                "0a5abd836531972c706429fae5ea55e654ee26bd7e30a12fbc4347de7cec4591")
    assert len(factor) == 258 and len(norm) == 515
    R = PolynomialRing(ZZ, "X")
    H = R([ZZ(int(c, 16)) for c in norm])
    s = ZZ(2)**31 * 3**24 * (7*701*2459*14423*1783867*5620469)**4
    coeffs = []
    for j, triple in enumerate(factor):
        a, b, d = (ZZ(int(t, 16)) for t in triple)
        scale, remainder = (s**(257-j)).quo_rem(d)
        assert remainder == 0
        coeffs.append((a*scale, b*scale))
    A, B = (R(list(c)) for c in zip(*coeffs))
    assert A.is_monic() and A.degree() == 257 and B.degree() == 256
    assert H == A**2 - 2*B**2 and H.is_monic() and H.degree() == 514
    assert all(abs(x) + 2*abs(y) <= ZZ(2)**(407*i)
               for i, (x, y) in enumerate(reversed(coeffs)))
    print("Verified the integral norm in degree 514 and the coefficient bound.")

    k = GF(31)
    for r, expected in [(23, [257]), (8, [1, 1, 255])]:
        assert k(r)**2 == 2
        g = (A + r*B).change_ring(k)
        assert g.is_squarefree()
        degrees = sorted(f.degree() for f, _ in g.factor())
        assert degrees == expected
        print(f"sqrt(2) = {r} modulo 31 gives degrees {degrees}.")
    assert H.change_ring(k).is_squarefree()
    print("The reduction of the norm modulo 31 is squarefree.")

    # The prime 3 is inert in Q(sqrt(2)). Count roots in extensions of
    # F_9 of degrees dividing 20 without factoring the polynomial.
    k = GF(9, "u", modulus=[1, 0, 1])
    assert k.gen()**2 == k(2)
    R9 = PolynomialRing(k, "X")
    x = R9.gen()
    g = R9([k(a) + k.gen()*k(b) for a, b in coeffs])
    assert g.is_monic() and g.degree() == 257 and g.is_squarefree()
    counts = {j: int(g.gcd(pow(x, 9**j, g) - x).degree())
              for j in (1, 2, 4, 5, 10, 20)}
    assert counts == {1: 0, 2: 2, 4: 2, 5: 5, 10: 17, 20: 257}
    print("Root counts over extensions of F_9 by degree", counts)

    # Newton's inequality at index 6 in both real embeddings of K.
    (r, s), (t, u), (v, w) = (coeffs[257-j] for j in (5, 6, 7))
    a = 6*251*(t*t + 2*u*u) - 7*252*(r*v + 2*s*w)
    b = 6*251*(2*t*u) - 7*252*(r*w + s*v)
    assert a < 0 and a*a > 2*b*b
    print("Newton's inequality at index 6 fails at both real places.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions for this check.")
    main()
