"""Certify two different minima over the K-affine family of one reduced generator.

Run with Sage Python. The input g and its map to D193 must already be
certified separately. The centers from reduced_centers.gp are untrusted.
"""
import argparse
import json
import re
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path

from sage.all import RealIntervalField

from affine import N, add, mul, norm, rational_poly, scale, translate
from bounds import D, variance, verify_roots


def load_map(path):
    raw = path.read_bytes()
    rows = []
    for key, size in (("gU", N+1), ("gV", N+1), ("psiU", N), ("psiV", N)):
        row, = re.findall(rf"^{key}\s*=\s*\[([^\]]+)\];", raw.decode(), re.M)
        rows.append(list(map(int, row.split(","))))
        assert len(rows[-1]) == size
    assert (rows[0][-1], rows[1][-1]) == (1, 0) and any(rows[1])
    print("Input SHA256", sha256(raw).hexdigest())
    return list(zip(*rows[:2])), list(zip(*rows[2:]))


def evaluate(f, t):
    v = (0, 0)
    for c in reversed(f):
        v = add(c, mul(t, v))
    return v


def integral_slopes(g):
    # Any prime below a denominator divides all centered trace differences.
    p = [(N, 0)]
    for j in range(1, 9):
        z = scale(-j, g[N-j])
        for i in range(1, j):
            z = add(z, scale(-1, mul(g[N-i], p[j-i])))
        p.append(z)
    d = gcd(*(norm(add(scale(N, p[j+1]), scale(-1, mul(p[1], p[j]))))
              for j in range(1, 8)))
    assert d > 0 and d & (d-1) == 0
    # At sqrt(2) a common residue must be the trace mod sqrt(2).
    c = p[1][0] % 2
    m = abs(norm(evaluate(g, (c, 0))))
    assert m and m % (1 << N)
    print("Trace", p[1], "gcd", d, "residue", c, "v2 of norm", (m & -m).bit_length()-1)
    return p[1]


def centered(zs, trace):
    v = tuple((c+N//2)//N for c in trace)
    a, b = add(trace, scale(-N, v))
    assert max(abs(a), abs(b)) <= N//2
    intervals = [variance(z) for z in zs]
    # A slope other than +/-1 has sum of squared embeddings at least 4.
    assert 4*min(x for x, _ in intervals)*N > sum(y for _, y in intervals)*N+2*(a*a+2*b*b)
    print("Centered variance intervals", intervals, "center", v, "new trace", (a, b))
    # Use the certified component errors of 2/D to bound the original T2.
    parts = [abs(c) for z in zs for x, y in z+[(x, -y) for x, y in z[1:]] for c in (x, y)]
    lo = sum(max(0, c-2)**2 for c in parts)
    hi = sum((c+2)**2 for c in parts)
    drop, rem = divmod(2*(trace[0]**2+2*trace[1]**2-a*a-2*b*b), N)
    assert rem == 0
    print("T2 decrease", drop, "minimum interval in units of 1/10000",
          (10000*lo//D**2-10000*drop, 10000*hi//D**2+1-10000*drop))
    return v, 4*min(x for x, _ in intervals)*D**2 > hi


def cells(z):
    # Lower bound on the product of the 256 nonreal distances for t in [j,j+1].
    assert all(abs(x)+2 < 512*D for x, y in z)
    def cell(j):
        return prod(max(0, j*D-x-2, x-(j+1)*D-2)**2 + max(0, y-2)**2
                    for x, y in z[1:]) // D**(N-1)
    return {j: cell(j) for j in range(-1024, 1024)}


def floor_radical(y):
    a = isqrt(2*y*y)
    return a if y >= 0 else -a-1


def unit(k):
    u = (1, 0)
    for _ in range(abs(k)):
        u = mul(u, (1 if k > 0 else -1, 1))
    return u


def norm_coefficients(g, v, k):
    return rational_poly(translate(g, v, unit(k)))


def sizes(row):
    return max(map(abs, row)).bit_length(), sum(x.bit_length() for x in row)


def budget(g, trace):
    # Only slopes +/-1 can match the original T2, checked by centered().
    u, w = trace
    radius = isqrt(u*u+2*w*w)
    choices = []
    for a in range((u-radius)//N, (u+radius)//N+1):
        for b in range((w-radius)//N, (w+radius)//N+1):
            drop = 4*(a*u+2*b*w) - 2*N*(a*a+2*b*b)
            if drop >= 0:
                row = norm_coefficients(g, (a, b), 0)
                choices.append((max(map(abs, row)), -drop, a, b))
    _, neg_drop, a, b = min(choices)
    print("At original T2 or below", len(choices), "shifts, least height at",
          (a, b), "T2 decrease", -neg_drop)
    return a, b


def least_height(g, zs, trial):
    a, b, k = trial
    h = max(map(abs, norm_coefficients(g, (a, b), k)))
    limit = 23*h  # Mahler measure <= sqrt(515)*height < 23*height.
    tables = [cells(z) for z in zs]
    outside = 512**(N-1)
    q, r = [min(outside, min(table.values())) for table in tables]
    print("Nonreal product lower bounds, bit lengths", q.bit_length(), r.bit_length())
    assert min(q, r) > 0 and outside*min(q, r) > limit
    assert 2**(N-1)*q*r > limit  # excludes every nonunit slope
    # One embedding of a unit of exponent +/-m has magnitude (1+sqrt(2))^m.
    cutoff = 1
    while True:
        u, w = unit(cutoff)
        if (u + floor_radical(w))**(N-1)*min(q, r) > limit:
            break
        cutoff += 1
    print("Absolute unit exponent strictly below", cutoff)
    # Only unit slopes up to sign with |k| < cutoff remain. Write
    # beta = unit(k)*(alpha-v). Both embeddings of v have modulus <= R.
    R = max(max(abs(j), abs(j+1)) for table, other in zip(tables, (r, q))
            for j, value in table.items() if value*other <= limit)
    print("Bound on shift coordinates", R)
    count = 0
    options = []
    for y in range(-R, R+1):
        s, t = floor_radical(y), floor_radical(-y)
        for x in range(-R, R+1):
            if tables[0].get(x+s, outside)*tables[1].get(x+t, outside) > limit:
                continue
            count += 1
            v = x, y
            if abs(norm(evaluate(g, v))) > h:
                continue
            print("Shift passing constant term", v)
            for power in range(1-cutoff, cutoff):
                row = norm_coefficients(g, v, power)
                options.append((max(map(abs, row)), sizes(row)[1], v, power))
    print("After product bound", count, "exact norms checked", len(options))
    options.sort()
    best = options[0]
    assert best[0] <= h
    print("Minimum height in bits", best[0].bit_length(),
          "ties (total bits, shift, power)", [o[1:] for o in options if o[0] == best[0]])
    return best[2:]


def t2_interval(zs, v, k):
    """Outward bounds in units of 1/10000, from the verified 40-bit grid."""
    R = RealIntervalField(256)
    total = R(0)
    for z, r in zip(zs, (R(2).sqrt(), -R(2).sqrt())):
        shift = v[0]+v[1]*r
        block = R(0)
        for i, (x, y) in enumerate(z):
            a = R(x-2, x+2)/D-shift
            b = R(y-2, y+2)/D
            block += (1 if i == 0 else 2)*(a**2+b**2)
        total += (1+r)**(2*k)*block
    return int((total*10000).lower().floor()), int((total*10000).upper().ceil())


def transformed(g, psi, v, k, digest, bounds):
    u = unit(k)
    # Resolve the +/- ambiguity with PARI's ordering, starting at X^513.
    row = norm_coefficients(g, v, k)
    leading_odd = next(c for c in row[-2::-2] if c)
    sign = 1 if leading_odd < 0 else -1
    u = scale(sign, u)
    inv = scale(sign, unit(-k))
    assert mul(u, inv) == (1, 0)
    G, P = (translate(f, v, u) for f in (g, psi))
    for f, original in ((G, g), (P, psi)):
        assert translate(f, scale(-1, mul(v, u)), inv) == original
    assert G[-1] == (1, 0) and any(b for a, b in G)
    coeff = rational_poly(G)
    assert len(coeff) == 2*N+1 and coeff[-1] == 1
    assert coeff == [c * sign**i for i, c in enumerate(row)]
    data = dict(source_gp_sha256=digest, shift=v, power=k, sign=sign,
                convention="beta = sign*(1+sqrt(2))^power*(alpha-shift[0]-shift[1]*sqrt(2)). "
                           "Constant first. coefficients gives the absolute polynomial. "
                           "g=u+v*sqrt(2), theta_D193=(psi_u+psi_v*sqrt(2))/g' in K[X]/(g).",
                t2_times_10000=bounds, degree=2*N, coefficients=list(map(str, coeff)))
    for key, row in zip(("u", "v", "psi_u", "psi_v"), (*zip(*G), *zip(*P))):
        data[key] = list(map(str, row))
    return (json.dumps(data, indent=2)+"\n").encode(), sizes(coeff)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("trial", type=int, nargs=3, help="shift x y and unit power k")
    ap.add_argument("--export", type=Path, help="write equations and maps to this directory")
    ap.add_argument("--budget", action="store_true", help="also minimize height without raising T2")
    args = ap.parse_args()
    path = args.folder/"reduced_poly.gp"
    digest = sha256(path.read_bytes()).hexdigest()
    g, psi = load_map(path)
    print("Original bits", sizes(rational_poly(g)))
    trace = integral_slopes(g)
    zs = [verify_roots(g, sign, args.folder/f"centers{j}.txt", scale=1)
          for j, sign in enumerate((1, -1), 1)]
    print("All 514 root disks certified")
    v, unit_only = centered(zs, trace)
    w, k = least_height(g, zs, args.trial)
    results = [("centered", v, 0), ("height", w, k)]
    if args.budget:
        assert unit_only
        results.append(("budget", budget(g, trace), 0))
    for name, shift, power in results:
        bounds = t2_interval(zs, shift, power)
        data, result = transformed(g, psi, shift, power, digest, bounds)
        print(name, "bits", result, "10000*T2", bounds, "SHA256", sha256(data).hexdigest())
        if args.export:
            args.export.mkdir(parents=True, exist_ok=True)
            (args.export/f"{name}.json").write_bytes(data)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
