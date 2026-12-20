"""Direct checks of the two Fourier calculations and the resulting local polynomial."""
from hashlib import sha256
import json
from unittest import TestCase

import numpy as np

from correlations188 import OUT, transform
from fourier190 import walsh_vector
from pairing import gram
from quadratic190 import (ROOT, SLOPES, U, V, characters, grid, interpolation,
                          quadratic, walsh)
from recognize import mul
from trace187 import GAMMA, P, PHI
from verify188 import checked, generator
from bounds190 import DEGREES, measured, check_precision, reconstruct
from y_lines import line_indices


class QuadraticTests(TestCase):
    def test_reconstruction(self):
        test = json.loads((ROOT/"bounds.json").read_text())
        self.assertEqual(test["measured"],measured())
        self.assertEqual(test["planned"],check_precision())
        # Exercise the entire matrix layout on small synthetic residues.
        root = generator(4)[2]
        inv = [pow(2**j,-1,P**4) for j in range(6)]
        class Example:
            def __init__(self,shift):
                self.shift = shift

            def __getitem__(self,key):
                i,j = key
                k = self.shift+DEGREES[i]+DEGREES[j]
                return (i+self.shift-j*root)*inv[k]%(P**4)
        counts = [0]*6
        for shift,i,j,k,pair in reconstruct(Example(0),Example(1),4,3,2):
            self.assertEqual(pair,(i+shift,-j))
            counts[k] += 1
        self.assertEqual(counts,[1,2,257,511,32895,32640])

    def test_walsh(self):
        rng = np.random.default_rng(190)
        x = rng.integers(P,size=(2,256,17))
        np.testing.assert_array_equal(walsh(walsh(x)),x*256%P)
        y = np.array(x[0,:,0],dtype=object)
        walsh_vector(y)
        np.testing.assert_array_equal(y%P,walsh(x)[0,:,0])

    def test_signed_pairs(self):
        # Sparse test. Enumerate ordered pairs directly using only the original
        # scalar maps and Weil pairing. No coset grid or character formula here.
        rng = np.random.default_rng(190)
        beta = gram()
        labels = line_indices(U,V)
        outside = int(labels[5,4])
        line = {0,*map(int,labels[3])}
        def act(j,y):
            l,r = transform(U,V,j)
            return l[y%256]^r[y//256]
        support = {outside,0}
        for j in range(8):
            ay = act(2**j,outside)
            for i in (0,4,13,19):
                support.add(ay^int(labels[3,i]))
            support.add(ay)
        support.remove(0)
        self.assertTrue(support.isdisjoint(line))
        values = np.zeros((65536,17),dtype=np.int64)
        values[sorted(support)] = rng.integers(P,size=(len(support),17))
        def fast(a):
            return quadratic(values,grid(SLOPES[3]),characters(),interpolation(),a)
        row = fast(156)
        np.testing.assert_array_equal(row,fast(GAMMA[-1]))
        tests = [0,1,3,17,156,255]
        check = np.zeros((256,17),dtype=np.int64)
        for k in range(8):
            for y in support:
                ay = act(2**k,y)
                for z in support:
                    if z^ay not in line:
                        continue
                    w = np.array(mul(values[y].tolist(),values[z].tolist(),PHI,P))
                    for b in tests:
                        bz = act(GAMMA.index(b)*2**k,z) if b else 0
                        check[b] += (-1)**beta(bz,y)*w
        np.testing.assert_array_equal(check[tests]%P,row[tests])
        self.assertGreater(len(set(row[b].tobytes() for b in tests)),1)

    def test_traces(self):
        data = json.loads((ROOT/"traces.json").read_text())
        hits = {r["residue"]:r["match"] for r in data["recognition"]}
        self.assertEqual(len(hits),36)
        self.assertEqual(set(hits),set(data["traces"]))
        for z,h in hits.items():
            self.assertIsNotNone(h)
            self.assertEqual(checked(z,data["scale"]**2),h)

    def test_local_coefficients(self):
        coeff = json.loads((OUT/"local257.json").read_text())["coefficients"]
        for n in (2,213):
            s = json.dumps([x%P**n for x in coeff],separators=(",",":"))
            for d in (ROOT,ROOT.parent/"theta_d189"):
                data = json.loads((d/f"matrices_{n}.json").read_text())
                self.assertEqual(data["coefficients_sha256"],sha256(s.encode()).hexdigest())
