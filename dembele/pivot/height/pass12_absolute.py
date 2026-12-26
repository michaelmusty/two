"""Two absolute subresultants for the centered pass-twelve polynomial."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from math import gcd, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from power_degree import INPUTS, PIVOT, build_verifier, disc, verify_determinants

N = 514
DIGEST = "06976f32354939d67be9f8d79ed381354d0703b0cb48e5da41df57fc613324e8"


def absolute_worker(tmp, name):
    # Leave the archived D193 workers intact. Only the dimension changes.
    src = (PIVOT / "theta" / name).read_text()
    assert src.count("#define N 257\n") == 1
    path = tmp / name
    path.write_text(src.replace("#define N 257\n", f"#define N {N}\n"))
    return path


def check(tmp):
    raw = (INPUTS / "projected/pass12/centered.json").read_bytes()
    assert sha256(raw).hexdigest() == DIGEST
    print("Centered equation SHA256", DIGEST)
    f = [(int(c), 0) for c in json.loads(raw)["coefficients"]]
    assert len(f) == N + 1 and f[-1] == (1, 0)
    disc.CACHE = tmp
    disc.WORKER = absolute_worker(tmp, "subresultants193.c")
    with redirect_stdout(StringIO()):
        m, (d, b, j, e), count, digest = disc.combine(disc.residues(f, 2))
    bound = disc.bound_bits(f)
    assert m.bit_length() > bound + 1 and b == e == 0
    assert max(abs(d), abs(j)).bit_length() <= bound
    print("CRT bound and modulus bits", bound, m.bit_length(), "primes", count)
    print("Residue SHA256", digest)
    exe = tmp / "verify"
    build_verifier(exe, absolute_worker(tmp, "verify193.c"))
    # At even degree the inverse test verifies the negative of S_1.
    verify_determinants(f, (d, 0, -j, 0), bound, exe)
    assert d < 0 and gcd(d, j) == 1 << 2910
    print("Absolute resultant and first principal subresultant gcd is 2^2910")
    delta = int(-d)
    index = isqrt(delta >> 2913)
    assert delta == index**2 << 2913 and index % 4 == 2
    odd = index // 2
    print("Discriminant bits", delta.bit_length(), "valuation 2915")
    print("Index bits", index.bit_length(), "valuation 1, odd part bits", odd.bit_length())

    def dominates(r):
        return sum(abs(a) * r**i for i, (a, _) in enumerate(f[:-1])) < r**N

    lo, hi = 0, 4096
    assert dominates(hi)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if dominates(mid):
            hi = mid
        else:
            lo = mid
    spread = (odd // hi**(N - 1)).bit_length() - 1
    assert spread > 900000 and odd > (hi**(N - 1) << spread)
    print("Root modulus below", hi, "exact triangular spread at least", spread)
    print("PARI threshold at least", 2 * spread + 3 * N + 31, "bits")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    with TemporaryDirectory() as directory:
        check(Path(directory))
