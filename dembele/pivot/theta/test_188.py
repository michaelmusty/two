"""Independent modular checks for the bounded search and local polynomial."""
import json
from unittest import TestCase

import numpy as np

from correlations188 import OUT, trace_row
from recognize import mul as schoolbook
from trace187 import PHI, P, N, trace
from verify188 import LIMIT, MOD, TRAINS, checked, generator, recover
from y_lines import line_indices, read_values


class ArithmeticTests(TestCase):
    def test_boundary(self):
        root = generator(N)[2]
        for a,b in [(LIMIT-1,-LIMIT+1),(-LIMIT+1,LIMIT-1),(1,2)]:
            v = (a+b*root)%MOD
            self.assertEqual(checked(v,1)["numerator"],[a,b])
            for n in TRAINS:
                self.assertIsNone(recover(v+P**n,1,n))
        self.assertIsNone(checked(LIMIT,1))
        self.assertIsNone(checked(-LIMIT*root,1))

    def test_pairing(self):
        basis = np.eye(17,dtype=int).tolist()
        for z in basis:
            self.assertEqual([c%MOD for c in trace_row(z)],
                             [trace(schoolbook(z,w,PHI,MOD))%MOD for w in basis])

    def test_survivors(self):
        data = json.loads((OUT/"recognition.json").read_text())
        for key in ("line_squares","order17"):
            self.assertEqual([x["slopes"] for x in data[key]],[[132,203]])
        self.assertEqual([len(data["multiplier_"+str(m)]) for m in (2,4,16,1)],[35,69,7,7])
        self.assertEqual(data["D"],256*data["S1"]["denominator"])
        for key in ("D","S1","S2","line_squares"):
            self.assertEqual(data[key],json.loads((OUT/"lattice.json").read_text())[key])


class IndependentResidues(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frob,cls.table = read_values()
        cls.s = np.array([17]+[0]*15+[-16],dtype=np.int64)
        basis = np.eye(17,dtype=int).tolist()
        cls.gram = np.array([[schoolbook(z,w,PHI,P) for w in basis] for z in basis])@cls.s%P

    def test_offsets(self):
        # Rebuild from cyclic shifts on D186 lines, without the scalar maps
        # or the high-precision expansion from correlations188.py.
        weights = np.array([pow(17,-1,P)]*2+[1]*15,dtype=np.int64)
        def shifts(lines,offsets):
            left = lines@self.gram%P
            right = sum(np.roll(lines,-j,axis=1) for j in offsets)
            return int(weights@(left*right).sum(axis=(1,2))%P)
        check = json.loads((OUT/"order17.json").read_text())
        for u,v,z in check["lines"]:
            lines = self.table[line_indices(u,v)]
            self.assertEqual(z%P,shifts(lines,[15*2**j%255 for j in range(8)]))
        offsets = json.loads((OUT/"offsets.json").read_text())
        lines = self.table[line_indices(*offsets["slopes"])]
        self.assertEqual([z%P for z in offsets["values"]],[shifts(lines,[j]) for j in range(255)])

    def test_polynomial(self):
        poly = json.loads((OUT/"local257.json").read_text())
        w = self.table[line_indices(*poly["slopes"])].sum(axis=1)%P
        self.assertEqual(w.tolist(),[[x%P for x in row] for row in poly["root_representatives"]])
        # Multiply all 257 linear factors directly in the residue field.
        coeff = [[1]+[0]*16]
        for i,z in enumerate(w):
            for _ in range(1 if i<2 else 17):
                ext = [[0]*17]+coeff
                for j,a in enumerate(coeff):
                    h = schoolbook(a,z.tolist(),PHI,P)
                    ext[j] = [(x-y)%P for x,y in zip(ext[j],h)]
                coeff = ext
                z = z@self.frob%P
        self.assertTrue(all(not any(row[1:]) for row in coeff))
        self.assertEqual([row[0] for row in coeff],[x%P for x in poly["coefficients"]])
