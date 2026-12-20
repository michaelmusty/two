"""Check the noncube in Section 4 by two determinants over F_31.

Use Python 3 with no external packages. The optional argument is the path
to input.bin or field-proof.zip. This check assumes the global identity.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile

N = 257
P = 31
DIGEST = "ad8874156f23070dc57bd288f4fe91871e2dc1a6759836145d3f4df4d941316a"
MEMBER = "dembele/pivot/results/theta_d196/cache/input.bin"


def determinant(rows):
    """Eliminate below each pivot in a copy of a square matrix modulo P."""
    a = [r[:] for r in rows]
    n = len(a)
    d = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            d = -d
        d = d*a[j][j] % P
        inv = pow(a[j][j], -1, P)
        tail = a[j][j+1:]
        for r in a[j+1:]:
            if r[j]:
                t = r[j]*inv % P
                r[j+1:] = [(x-t*y) % P for x, y in zip(r[j+1:], tail)]
                r[j] = 0
    return d


def check(path):
    if path.suffix == ".zip":
        with ZipFile(path) as archive:
            raw = archive.read("field-proof/" + MEMBER)
    else:
        raw = path.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("The certificate does not match the paper input.")
    stream = BytesIO(raw)

    def integer():
        size = int.from_bytes(stream.read(4), "little", signed=True)
        x = int.from_bytes(stream.read(abs(size)), "little")
        return (-x if size < 0 else x) % P

    def quadratic():
        return (integer() + 8*integer()) % P

    def symmetric():
        a = [[0]*N for _ in range(N)]
        for i in range(N):
            for j in range(i, N):
                a[i][j] = a[j][i] = quadratic()
        return a

    assert 8**2 % P == 2 and (5**2 + 5 + 1) % P == 0
    f = [quadratic() for _ in range(N+1)]
    B0, B1 = symmetric(), symmetric()
    c = [(quadratic() + 5*quadratic()) % P for _ in range(N)]
    # T is needed for the global identity only.
    assert f[-1] == 1 and sum(f) % P == 0
    fp = sum(i*x for i, x in enumerate(f)) % P
    d = determinant(B0)
    border = [[(x-4*y) % P for x, y in zip(row, other)] + [row[0]]
              for row, other in zip(B0, B1)] + [c + [0]]
    m = determinant(border)
    assert (fp, d, m) == (4, 25, 13)
    b = -d*d*fp*fp*m % P
    assert b == 14 and pow(b, 10, P) == 25
    print("f'(1), det(B0), bordered determinant =", fp, d, m)
    print("b(1) =", b, "and b(1)^10 =", pow(b, 10, P), "modulo", P)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions for this check.")
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python3 check_cube.py [input.bin or field-proof.zip]")
    if len(sys.argv) == 2:
        source = Path(sys.argv[1])
    else:
        source = Path(__file__).resolve().parents[2] / MEMBER
        if not source.is_file():
            source = source.with_name("field-proof.zip")
    check(source)
