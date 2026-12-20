"""Check the oriented traces and their dependence on one coefficient embedding."""
from copy import deepcopy
import json
from unittest import TestCase

from binary194 import MUL
from orient202 import (D194, DEST, LABELS, INDEX, M, character, compare, compute,
                       grouped, interpolate, minimal, target)


class OrientedTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DEST/'oriented.json').read_bytes())

    def test_replay(self):
        self.assertEqual(compare(compute()), self.data)

    def test_conjugates(self):
        raw = json.loads((D194/'quartics.json').read_bytes())
        roots, _ = interpolate()
        coeffs = self.data['coefficients']
        for j, b in enumerate(roots):
            q = target(coeffs, M, b)
            for i, t in enumerate(LABELS):
                for _ in range(2*j):
                    t = MUL[t][t]
                self.assertEqual(q[i], raw['quartics'][INDEX[t]])
        for indices, entry in zip(grouped(LABELS, INDEX, 2), raw['orbits']['2']):
            rows = [tuple(map(sum, zip(*(coeffs[i][j] for i in indices)))) for j in range(4)]
            self.assertEqual(rows, [tuple(entry['integral'])]+[(0, 0)]*3)

    def test_one_embedding(self):
        data = self.data
        candidates = set(range(256))
        for row in data['records']:
            for t, a in zip(row['q2_masks'], row['traces']):
                roots = [x for x in range(256) if minimal(x) == 357 and character(t, x) == a]
                self.assertEqual(roots, [230])
                candidates.intersection_update(roots)
        self.assertEqual(candidates, {230})
        changed = deepcopy(data)
        t = changed['records'][1]['traces']
        t[:] = t[2:]+t[:2]  # same minimal polynomials and same action, wrong orientation
        with self.assertRaises(AssertionError):
            compare(changed)
