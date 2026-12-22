"""Check two field equations or rebuild a saved checkpoint. Run via Sage."""
import json
from pathlib import Path
import sys

from sage.all import PolynomialRing, ZZ, matrix


def check_equations(x, y):
    R = PolynomialRing(ZZ, "x")
    rows = []
    discriminants = []
    for tag, path in zip(("x", "y"), (x, y)):
        obj = json.loads(path.read_text())
        f = R([ZZ(c) for c in obj["coefficients"]])
        u, v = ([int(c) for c in obj[k]] for k in ("u", "v"))
        assert len(u) == len(v) == 258 and (u[-1], v[-1]) == (1, 0)
        assert f.degree() == 514 and f == R(u)**2 - 2*R(v)**2
        d = abs(f.resultant(f.derivative()))
        assert d > 0
        discriminants.append(d)
        print(tag, "absolute discriminant bits", d.nbits(), "valuation at 2", d.valuation(2))
        rows.extend((f"{tag}U={u};", f"{tag}V={v};"))
        if tag == "y":
            for key, name in (("psi_u", "pU"), ("psi_v", "pV")):
                coefficients = [int(c) for c in obj[key]]
                assert len(coefficients) == 257
                rows.append(f"{name}={coefficients};")
    assert discriminants[0].gcd(discriminants[1]) == 2**2913
    print("GCD of the two absolute polynomial discriminants is 2^2913")
    with Path("polynomials.gp").open("x") as out:
        print(*rows, sep="\n", file=out)


def checkpoint(ordering, change):
    from fpylll import IntegerMatrix
    # Signs and order of real coordinates can change when the defining
    # generator changes. Absolute values in the first row distinguish them.
    rows = [list(map(int, s.strip("[]\n").split()))
            for s in Path("unsorted.txt").read_text().splitlines() if s != "]"]
    assert len(rows) == 512 and all(len(row) == 514 for row in rows)
    assert len(set(map(abs, rows[0]))) == 514 and all(rows[0])
    index = sorted(range(514), key=lambda j: abs(rows[0][j]))
    perm = json.loads(ordering.read_text())
    assert sorted(map(abs, perm)) == list(range(1, 515))
    indices = [index[abs(k)-1] for k in perm]
    signs = [1 if k*rows[0][j] > 0 else -1 for k, j in zip(perm, indices)]
    data = [[s*row[j] for s, j in zip(signs, indices)] for row in rows]
    with Path("rows.txt").open("x") as out:
        out.write("[")
        for row in data:
            out.write("[" + " ".join(map(str, row)) + "]\n")
        out.write("]\n")
    raw = change.read_text().strip()
    assert raw.startswith("BKZU = [") and raw.endswith("];")
    U = matrix(ZZ, [list(map(int, row.split(","))) for row in raw[8:-2].split(";")])
    assert U.dimensions() == (512, 512)
    A = U * matrix(ZZ, data)
    for name, M in (("ckU", U), ("ckA", A)):
        with Path("rows.txt."+name).open("x") as out:
            out.write(str(IntegerMatrix.from_matrix(M)))
    print("Reconstructed the projected rows, change of basis and reduced matrix")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 4:
        raise SystemExit("Run with assertions enabled and two input paths")
    {"equations": check_equations, "checkpoint": checkpoint}[sys.argv[1]](
        *map(Path, sys.argv[2:]))
