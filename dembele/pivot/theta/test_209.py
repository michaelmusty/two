"""Replay D209, count actual roots in the quadratic field and check PARI factors."""
import json
from unittest import TestCase

import numpy as np
from sage.all import pari

from prym209 import DEST, model, report


class PrymTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(enumerate_base=True),
                         json.loads((DEST/'counts.json').read_bytes()))

    def test_quadratic_independent(self):
        # Integer tables for a+b*u where u^2 = 2u-3, encoding a+31*b.
        v = np.arange(961, dtype=np.int32)
        a, b = v[:, None] % 31, v[:, None] // 31
        c, d = v % 31, v // 31
        plus = (a+c) % 31 + 31*((b+d) % 31)
        times = (a*c-3*b*d) % 31 + 31*((a*d+b*c+2*b*d) % 31)
        inv = (times == 1).argmax(axis=1)
        self.assertTrue((times[v[1:], inv[1:]] == 1).all())
        _, _, forms, points, *_ = model()
        x = np.array(points[1], dtype=np.int32).T

        def value(form):
            y = np.zeros(x.shape[1], dtype=np.int32)
            for exps, coeff in form.dict().items():
                mon = int(coeff)
                for i, e in enumerate(exps):
                    for _ in range(e):
                        mon = times[mon, x[i]]
                y = plus[y, mon]
            return y

        ell, A, P = map(value, forms)
        B = times[P, inv[ell]]
        good = (ell != 0) & (plus[times[2, times[A, times[A, A]]], times[B, B]] != 0)
        # Try every z directly, avoiding polynomial gcd and discriminant heuristics.
        z = v[:, None]
        y = plus[times[2, times[z, times[z, z]]], times[z, times[3, A[good]]]]
        n = (plus[y, B[good]] == 0).sum(axis=0)
        self.assertEqual(np.bincount(n).tolist(), [218, 362, 0, 812])
        self.assertEqual(int(n.sum()), 2798)

    def test_level(self):
        *_, levels = model()
        expected = json.loads((DEST/'counts.json').read_bytes())['traces']
        found = []
        for power, row in enumerate(levels.splitlines()[2:5]):
            f = pari(row.strip().rstrip(','))
            for g in f.factor()[0]:
                d = int(g.poldegree())
                if g == pari('z-32') or 48 % d:
                    continue
                found.append([power, d, -(48//d)*int(g.polcoef(d-1))])
        self.assertEqual(sorted(found), sorted(expected))
        self.assertEqual([row for row in found if row[2] == -18], [[2, 48, -18]])
