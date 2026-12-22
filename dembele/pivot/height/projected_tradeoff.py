"""Find the smallest T2 in this affine family improving both previous bit counts."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

from affine import N
from affine_reduced import (integral_slopes, load_map, norm_coefficients,
                            sizes, t2_interval, transformed)
from bounds import variance, verify_roots


def main(folder):
    path = folder / "reduced_poly.gp"
    g, psi = load_map(path)
    u, w = integral_slopes(g)
    zs = [verify_roots(g, sign, folder / f"centers{j}.txt", scale=1)
          for j, sign in enumerate((1, -1), 1)]
    assert max(abs(u), abs(w)) <= N//2
    start = t2_interval(zs, (0, 0), 0)

    # Search through a known feasible shift. Other than +/-1, an integral
    # slope has sum of squares of its two real embeddings at least 4.
    limit = 27142
    assert 4*min(variance(z)[0] for z in zs)*10000 > start[1]+10000*limit
    # 2*((N*a-u)^2 + 2*(N*b-w)^2) = 2*(u^2+2*w^2) + N*delta.
    radius = isqrt(u*u+2*w*w+N*limit//2)
    options = []
    count = 0
    for a in range((u-radius)//N, (u+radius)//N+1):
        for b in range((w-radius)//N, (w+radius)//N+1):
            delta = 2*N*(a*a+2*b*b) - 4*(u*a+2*w*b)
            if delta > limit:
                continue
            count += 1
            high, total = sizes(norm_coefficients(g, (a, b), 0))
            if high < 3410 and total < 960774:
                options.append((delta, high, total, (a, b)))
    assert options
    print("Shifts within T2 increase", limit, "examined", count, "passing", len(options))
    delta, high, total, shift = min(options)
    print("Least increase and ties", [x for x in options if x[0] == delta])
    bounds = t2_interval(zs, shift, 0)
    assert bounds == tuple(x+10000*delta for x in start) and bounds[1] < 101756601245
    data, bits = transformed(g, psi, shift, 0, sha256(path.read_bytes()).hexdigest(), bounds)
    assert bits == (high, total)
    print("balanced bits", bits, "10000*T2", bounds, "SHA256", sha256(data).hexdigest())
    (folder / "balanced.json").write_bytes(data)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main(Path(sys.argv[1]))
