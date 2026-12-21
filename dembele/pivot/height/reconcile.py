"""Compare the saved reductions. This does not rerun the field proofs."""

from hashlib import sha256
import json
from pathlib import Path
import re


PIVOT = Path(__file__).resolve().parents[1]
BASES = PIVOT / "reduce/results"
SEARCHES = PIVOT / "results/height"
ORIGINAL = PIVOT / "results/theta_d193/polynomial514.json"


def check_files(manifest):
    for line in manifest.read_text().splitlines():
        digest, name = line.split()
        path = manifest.parent / name
        assert sha256(path.read_bytes()).hexdigest() == digest, path


def rows(data, keys):
    return [list(map(int, data[k])) for k in keys]


def read_result(name, source):
    """Put both formats in constant-first order with ordinary integers."""
    search = name in ("dual", "primal")
    if search:
        folder = SEARCHES / name
        check_files(folder / "outputs.sha256")
        raw = (folder / "verified-map.json").read_bytes()
        equation = json.loads((folder / "verified-equation.json").read_bytes())
        assert equation["sha256"] == sha256(raw).hexdigest()
        assert equation["source"] == source
        data = json.loads(raw)
        coeff = [int(s, 16) for s in equation["coefficients"]]
        assert sizes(coeff) == (equation["height_bits"], equation["total_bits"])
        log = folder / "search.log"
    else:
        folder = BASES / name
        data = json.loads((folder / "reduced_map.json").read_bytes())
        g = json.loads((folder / "reduced_poly.json").read_bytes())
        assert g["degree"] == 257 and rows(g, "uv") == rows(data, "uv")
        equation = json.loads((folder / "reduced_norm_poly.json").read_bytes())
        coeff = list(map(int, equation["coefficients"]))
        log = folder / "accept_check.log"
        for filename, value in (("h09.log", "1"), ("h11.log", "True")):
            assert f"F(Psi, g') mod g = 0: {value}" in (folder / filename).read_text().splitlines()

    cert, = re.findall(r"^CERTIFIED 257 (\d+) (\d+)$", log.read_text(), re.M)
    count, bound = map(int, cert)
    assert 61 * count >= bound > 0
    if search:
        assert (count, bound) == (equation["split_primes"], equation["bound"])

    u, v, c, d = rows(data, ("u", "v", "psi_u", "psi_v"))
    assert len(u) == len(v) == 258 and (u[-1], v[-1]) == (1, 0) and any(v)
    assert len(c) == len(d) == 257
    assert equation["degree"] == 514
    if not search:
        # Match the JSON to the actual GP inputs to the two exact checks.
        gp = (folder / "reduced_poly.gp").read_text()
        for key, row in zip(("gU", "gV", "psiU", "psiV"), (u, v, c, d)):
            entries = re.search(rf"^{key}\s*=\s*\[([^]]+)\];", gp, re.M)
            assert entries and list(map(int, entries[1].split(","))) == row, (name, key)

    # Independently form N(g) = u^2 - 2 v^2 over the integers.
    g = list(zip(u, v))
    norm = [0] * 515
    for i, (a, b) in enumerate(g):
        for j, (x, y) in enumerate(g):
            norm[i+j] += a*x - 2*b*y
    assert norm == coeff, name
    assert max(map(abs, coeff)) == abs(coeff[0]), name
    return coeff, g, list(zip(c, d)), data["choice"]


def sizes(coeff):
    lengths = [a.bit_length() for a in coeff]
    return max(lengths), sum(lengths)


def rescale(row):
    """Return e^d P(X/e) with e = 3 - 2 sqrt(2), d = len(row) - 1."""
    x, y = 1, 0
    result = []
    for a, b in reversed(row):
        result.append((a*x + 2*b*y, a*y + b*x))
        x, y = 3*x - 4*y, 3*y - 2*x
    return result[::-1]


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    original = ORIGINAL.read_bytes()
    source = sha256(original).hexdigest()
    check_files(BASES / "SHA256SUMS")
    print("         relative max    absolute max    absolute total (bits)")
    maximum, total = sizes([int(s, 16) for s in json.loads(original)["coefficients"]])
    print(f"{'D193':8} {'-':>12} {maximum:>15,} {total:>17,}")
    results = {}
    for name in ("dual", "primal", "lll", "bkz40", "bkz60"):
        results[name] = read_result(name, source)
        coeff, relative, _, _ = results[name]
        relative_max = max(x.bit_length() for pair in relative for x in pair)
        maximum, total = sizes(coeff)
        print(f"{name:8} {relative_max:>12,} {maximum:>15,} {total:>17,}")
    h, g, psi, choice = results["lll"]
    h1, g1, psi1, choice1 = results["primal"]
    assert choice == [408, 0, 0, 0, 0, 0] and choice1 == [408, 0, 0, -2, 0, 0]
    assert rescale(g) == g1 and rescale(psi) == psi1
    assert [i for i in range(515) if h[i] == h1[i]] == [0, 514]
    print("Column 408: all 258 coefficients of g and 257 of Psi match after scaling.")
    print("The two norms agree exactly at degrees 0 and 514.")


if __name__ == "__main__":
    main()
