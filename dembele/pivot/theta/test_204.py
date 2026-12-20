"""Alternative checks of the finite input for the small trace field argument."""
from itertools import product
import json
from unittest import TestCase

from sage.all import AA, GF, NumberField, ZZ, gcd
from tracefield204 import DEST, X, R, candidates, octic, report


class TraceFieldTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(), json.loads((DEST/'small.json').read_bytes()))

    def test_range(self):
        # Independently isolate all real roots. Use both signs, looser
        # bounds, and division modulo 2 instead of parity rules.
        m = (X**2+X+1).change_ring(GF(2))
        good = set()
        for n, ranges in [(2, [range(-9, 10), range(-7, 8)]),
                          (3, [range(-24, 25), range(-26, 27), range(-9, 10)])]:
            for v in product(*ranges):
                f = R(list(v)+[1])
                if f.change_ring(GF(2)) % m or not f.is_irreducible():
                    continue
                roots = f.roots(AA, multiplicities=False)
                if len(roots) == n and max(t*t for t in roots) <= 8:
                    good.add(f)
        both = set(candidates())
        both.update((-1)**g.degree()*g(-X) for g in candidates())
        self.assertEqual(len(good), 24)
        self.assertEqual(good, both)

    def test_arithmetic(self):
        for g in candidates():
            H = NumberField(g, 'a')
            self.assertEqual(H.discriminant(), g.discriminant())
            self.assertEqual(H.class_number(proof=True), 1)
            if g.degree() == 3:
                [P] = [P for P in H.primes_above(2) if P.norm() == 2]
                [r] = [i for i in range(8) if H.gen()-i in P**3]
                self.assertTrue(any(int(u.polynomial()(r) % 8) in (3, 5)
                                    for u in H.unit_group(proof=True).gens_values()))

    def test_unit_products(self):
        # Independent embeddings via the Chebyshev recurrence.
        K = NumberField(octic(), 'b')
        b = K.gen()
        c = [K(2), b]
        for i in range(2, 16):
            c.append(c[-1]*b-c[-2])
        a = [K(1)]
        for t in c[1::2]:
            a += [x*(1+t)**2 for x in a]
        d = [int(gcd([ZZ(y) for y in (u-1).list()])) for u in a]
        self.assertEqual([d.count(i) for i in range(3)], [2, 216, 38])
