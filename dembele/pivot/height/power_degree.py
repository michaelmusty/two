"""Certify the minimum through relative degree 255. Run with sage -python."""

import argparse
import json
import struct
import subprocess
import sys
from contextlib import redirect_stdout
from io import StringIO
from itertools import pairwise
from math import gcd, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from sage.all import ZZ
from sage.env import SAGE_LOCAL

from affine import N, S
from affine_reduced import integral_slopes, load_map
from bounds import D, variance, verify_roots

PIVOT = Path(__file__).resolve().parents[1]
INPUTS = PIVOT / "results/height"
sys.path.insert(0, str(PIVOT / "theta"))
import discriminant193 as disc

CASES = (
    "projected/pass8",
    "projected/pass7/col4",
    "projected/pass6",
    "projected/pass3",
    "center60/pass9",
    "center60/col5",
    "center60/col1",
    "D193",
)


def build_verifier(exe, source=PIVOT / "theta/verify193.c"):
    prefix = Path(SAGE_LOCAL)
    subprocess.run(
        [
            "cc",
            "-O3",
            "-std=c11",
            "-Wall",
            "-Wextra",
            f"-I{prefix}/include",
            f"-L{prefix}/lib",
            f"-Wl,-rpath,{prefix}/lib",
            str(source),
            "-lflint",
            "-lgmp",
            "-o",
            str(exe),
        ],
        check=True,
    )


def verify_determinants(f, values, bound, exe):
    # The second D193 worker uses a resultant and an inverse, at other primes.
    def encode(x):
        n = (abs(x).bit_length() + 7) // 8
        return struct.pack(">i", -n if x < 0 else n) + int(abs(x)).to_bytes(n, "big")

    data = b"".join(encode(x) for pair in f for x in pair) + b"".join(map(encode, values))
    count = 0
    while 59 * count <= bound + 1:
        start = (1 << 59) + (count << 10)
        result = subprocess.run(
            [str(exe), str(start), "4096"], input=data, stdout=subprocess.PIPE, check=True
        )
        primes = list(map(int, result.stdout.split()))
        assert len(primes) == 4096 and start < primes[0] and primes[-1] < start + (1 << 22)
        assert all(a < b for a, b in pairwise(primes))
        assert all(p < 1 << 60 and p % 8 in (1, 7) and ZZ(p).is_prime(proof=True) for p in primes)
        count += len(primes)
    print("Verified both determinants at", count, "other split primes")


def determinants(f, exe):
    # Use the existing split-prime calculation with a fresh, private cache.
    with TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
        disc.CACHE = Path(tmp)
        m, values, primes, digest = disc.combine(disc.residues(f, 1))
    bound = disc.bound_bits(f)
    assert m.bit_length() > bound + 1
    assert all(abs(x).bit_length() <= bound for x in values)
    verify_determinants(f, values, bound, exe)
    result = disc.check_invariants(values)
    print("CRT bound and modulus bits", bound, m.bit_length(), "primes", primes)
    print("Residue SHA256", digest)
    content = gcd(*values[:2])
    assert content > 0 and content == 1 << (content.bit_length() - 1)
    print("Discriminant coordinate gcd is 2^" + str(content.bit_length() - 1))
    return result


def index(data):
    a, b = data["norm_v2"]
    assert data["odd_part"] == 1 and data["norm_gcd_power_of_two"] == min(a, b)
    field = 2913 - N * 3
    q, r = divmod(a - field, 2)
    assert q >= 0 and r == 0
    print("Norm valuations", a, b, "odd gcd 1, index valuation", q)
    return q


def affine_bound(f, zs, scale):
    t = integral_slopes(f)
    w = tuple((x + N // 2) // N for x in t)
    a, b = (x - N * y for x, y in zip(t, w))
    assert max(abs(a), abs(b)) <= 128
    lo, hi = zip(*(variance(z) for z in zs))
    residual = 2 * (a * a + 2 * b * b)
    cap = sum(hi) * scale**2 + (residual + N - 1) // N
    assert 4 * min(lo) * scale**2 > cap
    assert sum(lo) * scale**2 > 3190
    print("Unique affine minimum up to sign, subtract", w)
    print("Centered T2 at most", cap)
    return cap


def products(z):
    # Lower bounds for squared distances, in units of 2^-32.
    points = z + [(x, -y) for x, y in z[1:]]
    assert len(points) == N
    ds = [
        [
            ((max(0, abs(x - u) - 4) ** 2 + max(0, abs(y - v) - 4) ** 2) << 32) // D**2
            for x, y in points
        ]
        for u, v in points
    ]
    left = set(range(N))
    i = max(left, key=lambda j: (sum(t * t for t in points[j]), -j))
    weights = [1] * N
    out = []
    # Start far from zero, then maximize the product with the selected points.
    for k in range(N):
        if k:
            i = max(left, key=lambda j: (weights[j], -j))
        left.remove(i)
        for j, d in enumerate(ds[i]):
            if i != j:
                weights[j] *= d
        v = min(w for j, w in enumerate(weights) if j not in left)
        assert v > 0
        out.append(v)
    return out


def check(name, exe):
    print("Input", name, flush=True)
    if name == "D193":
        directory = INPUTS
        scale, f = disc.integral()
        f = [(int(a), int(b)) for a, b in f]
        data = json.loads((PIVOT / "results/theta_d193/discriminant.json").read_text())
        assert data["source"] == disc.DIGEST and data["scale"] == scale == S
        print("Using the D193 determinant certificate for", data["source"])
    else:
        directory = INPUTS / name
        source = PIVOT / "reduce/results/bkz60" if name == "center60/col1" else directory
        f, _ = load_map(source / "reduced_poly.gp")
        scale = 1
        data = determinants(f, exe)
    e = index(data)
    zs = [
        verify_roots(f, s, directory / f"centers{i}.txt", scale) for i, s in enumerate((1, -1), 1)
    ]
    print("Verified 514 root disks")
    cap = affine_bound(f, zs, scale)
    # For degree k the leading coefficient c satisfies T2 >= A[k] |Norm(c)|.
    a, b = map(products, zs)
    A = [
        2 * isqrt(x * y) * scale ** (2 * k) // ((k + 1) << (32 * k))
        for k, (x, y) in enumerate(zip(a, b))
    ]
    assert len(A) == N
    bounds = [A[k] >> (e // (N - k)) for k in range(2, N - 1)]
    low = min(bounds)
    assert low > cap and low >= 10**9
    print("Degrees 2 to 255, T2 at least", low)
    print("Lower bound in powers of two, 2^" + str(low.bit_length() - 1))
    print("Weakest bound in degree", 2 + bounds.index(low))
    # Include degree 256 if the leading coefficient is integral at all odd primes.
    top = A[-1] >> e
    assert top > cap
    print(
        "Degree 256, odd denominator ideal norm times T2 at least 2^", top.bit_length() - 1, sep=""
    )
    for label, cutoff in (("Below centered T2", cap), ("Below 3190", 3190)):
        power = (top // cutoff).bit_length() - 1
        assert power >= 0 and top >= (1 << power) * cutoff
        # For the reduced equations every odd prime in the index
        # splits and only one of its two factors can occur.
        integer = power if name != "D193" else power // 2
        print(
            label,
            "odd denominator norm > 2^"
            + str(power)
            + ", odd integer denominator > 2^"
            + str(integer),
        )
        if cutoff == 3190:
            assert power >= 2322
            if name == "projected/pass8":
                assert power >= 3350
    print("Verified the minimum through degree 255 for", name, flush=True)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run with sage -python and assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=(*CASES, "projected/pass12"),
                        help="check a single equation instead of the original eight")
    args = parser.parse_args()
    with TemporaryDirectory() as work:
        verifier = Path(work) / "verify"
        build_verifier(verifier)
        for case in ([args.case] if args.case else CASES):
            check(case, verifier)
    if not args.case:
        print("All eight degree checks passed")
