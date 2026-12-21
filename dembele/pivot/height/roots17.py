"""Compare normalized Weil values and their square roots on C (Sage Python)."""
import json
from itertools import product
from pathlib import Path
import sys

from sage.all import (ComplexIntervalField, NumberField, PolynomialRing, QQ,
                      ZZ, Zmod, gcd, lcm, vector)

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from control_field import H, coordinates, roots
from lines import Unramified
from recognize import P, check_overlap, load

RESULTS = PIVOT / "results"
D = 7 * 701 * 1783867
# Indices in the two ordered lists from Unramified.points, before alignment.
BLOCKS = [
    ([3], [1]),
    ([8, 13], [6, 11]),
    ([0, 6, 9, 12], [4, 7, 10, 13]),
    ([4, 5, 7, 11], [2, 3, 5, 9]),
    ([1, 2, 10, 14], [0, 8, 12, 14]),
]


def root_unit(a, R, residue, n):
    """Lift the unique square root which itself is a square modulo 31."""
    q = P**17
    b = residue.power([c % P for c in a], (q+1)//4)
    assert any(b) and residue.mul(b, b) == [c % P for c in a]
    v = residue.power(b, q-2)
    # Inverse square root Newton iteration, doubling precision each time.
    for _ in range((n-1).bit_length()):
        t = R.mul(a, R.mul(v, v))
        v = [x*((R.m+1)//2) % R.m for x in R.mul(v, R.sub([3]+[0]*16, t))]
    y = R.mul(a, v)
    assert R.mul(y, y) == a and [c % P for c in y] == b
    return y


def packets(R, values):
    # D186 uses shift 6 between packets and rotation 7 to the root of H.
    for i, shift in [(1, 7), (2, 13)]:
        yield [R.orbit(v)[shift] for v in R.points(values, i)]


def reconstruct(R, basis, K, index_den, vs, scale, train):
    """Form the polynomial of scaled entries first, then lift its coefficients."""
    cs = [[1]+[0]*16]
    for v in vs:
        v = [c*scale % R.m for c in v]
        cs.append([0]*17)
        for i in range(len(cs)-1, 0, -1):
            cs[i] = R.sub(cs[i], R.mul(v, cs[i-1]))
    A, inv = basis
    mod = Zmod(R.m)
    m = P**train
    coeff = []
    for z in cs:
        target = mod(index_den) * vector(mod, z)
        row = [(int(c)+m//2) % m-m//2 for c in target*inv]
        # Check the power-basis evaluation at all 256 digits.
        assert vector(mod, row)*A == target
        a = K(row)/index_den
        assert a.is_integral()
        coeff.append(a)
    return PolynomialRing(K, "X")(coeff[::-1])


def packed(a):
    den = a.denominator()
    return dict(denominator=int(den),
                numerator_low_to_high=[int(ZZ(x*den)) for x in a.list()])


def interval(y, embeddings):
    z = sum(abs(y.polynomial()(a))**2 for a in embeddings)
    # Return a short outward-rounded decimal enclosure with exact endpoints.
    unit = 10**max(0, len(str(ZZ(z.lower().floor())))-9)
    lo = int((z.lower().exact_rational()/unit).floor())
    hi = int((z.upper().exact_rational()/unit).ceil())
    assert lo > 0 and hi == lo+1
    return [lo * unit, hi * unit]


def measure(a, nf, embeddings):
    c = vector(QQ, list(nf.nfalgtobasis(a)))
    denominator = int(c.denominator())
    # PARI's first basis element is 1. Modulo Z, remove the rational content.
    h = gcd(c[1:])
    assert h > 0
    y = (a-c[0])/h
    y -= round(y.trace()/17)
    assert y.is_integral() and abs(y.trace()) <= 8
    f = y.minpoly()
    assert f.degree() == 17 and f.is_irreducible()
    return dict(denominator=denominator, content=str(h),
                generator=packed(y), T2=interval(y, embeddings),
                coefficient_bits=max(abs(ZZ(t)).nbits() for t in f.list()))


def main():
    inputs = load(sorted(RESULTS.glob("weil_256_*.txt")))
    check_overlap(load([RESULTS / "weil_32_1_30.txt"]), inputs)
    n, values = inputs
    assert n == 256 and P == 31
    R, residue = Unramified(n), Unramified(1)
    basis = coordinates(R, roots(R, n)[0])
    K = NumberField(PolynomialRing(QQ, "x")(H), "t")
    nf = K.pari_nf()
    assert list(nf.nfalgtobasis(K(1))) == [1]+[0]*16
    index_den = int(lcm([K(x).denominator() for x in nf.nf_get_zk()]))
    embeddings = K.defining_polynomial().roots(ComplexIntervalField(256), multiplicities=False)
    assert len(embeddings) == 17
    assert all(sorted(j for b in BLOCKS for j in b[i]) == list(range(15)) for i in (0, 1))
    pts = list(packets(R, values))
    report = dict(H=H, scale=D, precision=n, basis_denominator=index_den, blocks=[])
    raw, radical = [], []
    for block in BLOCKS:
        v = [row[j] for row, indices in zip(pts, block) for j in indices]
        r = [root_unit(z, R, residue, n) for z in v]
        A = reconstruct(R, basis, K, index_den, v, D**4, 232)
        B = reconstruct(R, basis, K, index_den, r, D**2, 144)
        X = A.parent().gen()
        assert A.degree() == B.degree() == len(v) and len(v) % 2 == 0
        assert A.is_irreducible() and B.is_irreducible()
        assert A(X**2) == B * B(-X)
        assert B(X**2).is_irreducible() and B(-X**2).is_irreducible()
        raw.append(-A[A.degree()-1])
        radical.append(-B[B.degree()-1])
        report["blocks"].append(dict(indices=block, B_low_to_high=[packed(a) for a in B]))
    witness = json.loads((RESULTS / "harbater_witness_d186.json").read_text())
    assert witness["base_low_to_high"] == H and witness["rotation"] == 7
    assert sum(raw) == K(witness["numerator_low_to_high"])/witness["denominator"]
    print("Five factors of degrees 2, 4, 8, 8, 8 checked in the Elkies field")
    print("All five satisfy A(X^2) = B(X) B(-X). All ten B(+/-X^2) are irreducible.")
    print("Sum of the scaled raw values equals the D186 witness.")
    cases = {"raw": sum(raw)/D**4, "roots": sum(radical)/D**2}
    # Exactly two choices per irreducible block, up to an overall sign.
    for eps in product((1, -1), repeat=4):
        weights = (1,)+eps
        label = "".join("+" if i == 1 else "-" for i in weights)
        cases[label] = sum(j*t for j, t in zip(weights, radical))/D**2
    assert cases["roots"] == cases.pop("+++++")
    out = {name: measure(a, nf, embeddings) for name, a in cases.items()}
    winner = min((k for k in out if k != "raw"), key=lambda k: out[k]["T2"][1])
    assert all(out[winner]["T2"][1] < t["T2"][0]
               for k, t in out.items() if k != winner)
    assert out["raw"]["denominator"] == D**4 and out["roots"]["denominator"] == D**2
    for k in dict.fromkeys(["raw", "roots", winner]):
        print(k, "denominator", out[k]["denominator"], "content", out[k]["content"],
              "T2 bounds", *out[k]["T2"], "coefficient bits", out[k]["coefficient_bits"])
    print("Least of the 16 signed sums up to sign", winner)
    report.update(comparison=out, best_signs=winner)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "x") as f:
            json.dump(report, f, indent=2)
            f.write("\n")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
