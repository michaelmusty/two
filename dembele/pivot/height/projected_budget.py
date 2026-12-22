"""Minimize each coefficient bit count within the previous T2 record, pass six."""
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
    start = t2_interval(zs, (0, 0), 0)
    # The earlier record is between these two endpoints in 1/10000 units.
    lower, upper = 101756601245, 101756601246
    limit = (lower-start[1])//10000
    assert 0 <= limit == (upper-start[0])//10000
    assert 4*min(variance(z)[0] for z in zs)*10000 > upper
    # The remaining slopes are +/-1. The increase in T2 upon shifting by
    # -(a+b*sqrt(2)) is integral, and the bound on it gives this radius.
    radius = isqrt(u*u+2*w*w+N*limit//2)
    options = []
    for a in range((u-radius)//N, (u+radius)//N+1):
        for b in range((w-radius)//N, (w+radius)//N+1):
            delta = 2*N*(a*a+2*b*b) - 4*(u*a+2*w*b)
            if delta <= limit:
                high, total = sizes(norm_coefficients(g, (a, b), 0))
                options.append((high, total, delta, (a, b)))
    print("Allowed T2 increase", limit, "exact shifts", len(options))
    for idx, name in enumerate(("budget", "total")):
        best = min(t[idx] for t in options)
        ties = [t for t in options if t[idx] == best]
        print(name, "minimum", best, "ties", ties)
        high, total, delta, shift = min(ties, key=lambda t: t[2])
        bounds = t2_interval(zs, shift, 0)
        assert bounds == tuple(x+10000*delta for x in start) and bounds[1] <= lower
        data, bits = transformed(g, psi, shift, 0, sha256(path.read_bytes()).hexdigest(), bounds)
        assert bits == (high, total)
        print(name, "bits", bits, "10000*T2", bounds, "SHA256", sha256(data).hexdigest())
        (folder / f"{name}.json").write_bytes(data)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main(Path(sys.argv[1]))
