"""Small tests on residue field calculations and the one-point lift."""
from ast import literal_eval
from hashlib import sha256
from unittest import TestCase
import numpy as np

from build import build_y
from pairing import isotropic, times
from y_lines import (P, PHI, FROB, RESULTS, line_indices, orbits, interpolation,
                     invariants, polymul, frobenius)


class YTests(TestCase):
    def test_lift(self):
        prev = None
        for n in (1,2,5,32,213):
            log = RESULTS / ("weil_y673_d186.txt" if n==1 else f"weil_y_lift_{n}.txt")
            source = build_y(False,lift=None if n==1 else n)
            text = log.read_text()
            self.assertTrue(text.startswith("INPUT "+sha256(source).hexdigest()+"\n"))
            self.assertTrue(text.rstrip().endswith("DONE|51_Y_WEIL" if n==1 else "DONE|54_Y_LIFT"))
            line, = [v for v in text.splitlines() if v.startswith("VALUE|")]
            tag,prec,a,b,cs = line.split("|")
            self.assertEqual((int(prec),a,b),(P if n==1 else n,"1","0"))
            vals = literal_eval(cs.strip())
            self.assertEqual(len(vals),17)
            self.assertTrue(all(0<=v<P**n for v in vals))
            if prev:
                self.assertEqual([v%prev[0] for v in vals],prev[1])
            prev = P**n,vals

    def test_partition(self):
        slopes = isotropic()
        reps = line_indices(*slopes[:2])
        seen = set()
        for i,pts in enumerate(reps):
            for t in FROB if i>1 else [1]:
                seen.update(times(t,int(pt)) for pt in pts)
        self.assertEqual(seen,set(range(1,65536)))
        for row in reps[:2]:
            self.assertEqual(set(row),{times(2,int(pt)) for pt in row})

    def test_cubic(self):
        # Independent schoolbook calculation for one triple of offset groups.
        groups = orbits()
        line = np.random.default_rng(186).integers(P,size=(255,17))
        v = np.zeros((3,255,17),dtype=np.int64)
        v[-1] = line
        obs = invariants(v,interpolation(),groups)[-1]
        i,j = 2,7
        r = list(zip(*np.triu_indices(len(groups)))).index((i,j))
        z = np.zeros(17,dtype=np.int64)
        for a,w in enumerate(line):
            y = w.tolist()
            for g in (groups[i],groups[j]):
                h = sum(line[(a+s)%255] for s in g)%P
                y = polymul(y,h.tolist(),PHI,P)
            z += y
        np.testing.assert_array_equal(z%P,obs[1+len(groups)+r])
        # Changing the origin and scalar-field generator preserves all functions.
        v[-1] = line[(2*np.arange(255)+13)%255]
        np.testing.assert_array_equal(obs,invariants(v,interpolation(),groups)[-1])
        v[-1] = line@frobenius()%P
        np.testing.assert_array_equal(obs@frobenius()%P,invariants(v,interpolation(),groups)[-1])
