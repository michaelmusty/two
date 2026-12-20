"""Independent small controls for the determinant colors and trace tables."""
import json
from unittest import TestCase

import numpy as np

from binary194 import INF,GAMMA,detexp
from trace187 import P
from labels198 import DEST,check,product
from trace187 import mul
from traces198 import possibilities


class ColorTests(TestCase):
    def test_color_field(self):
        rng=np.random.default_rng(198)
        a,b=rng.integers(P,size=(2,41,17))
        out=product(a,b)
        for x,y,v in zip(a,b,out):
            self.assertEqual(v.tolist(),mul(x.tolist(),y.tolist(),P))
        for i in range(1,255):
            x=GAMMA[i]
            self.assertEqual(detexp(0,x),i%3)
            self.assertEqual(detexp(x,INF),0)

    def test_rescale(self):
        A=np.zeros((257,257,17),dtype=np.int64)
        for i in range(257):
            for j in range(i):
                A[i,j,0]=A[j,i,0]=(i+1)*(j+1)*pow(255,detexp(i,j),P)%P
        self.assertEqual(check(A),32640)
        A[71,72,0]=(A[71,72,0]+1)%P
        with self.assertRaises(AssertionError):
            check(A)

    def test_table(self):
        data=json.loads((DEST/'traces.json').read_bytes())
        self.assertEqual(data['proof_data'],json.loads((DEST/'labels.json').read_bytes())['proof_data'])
        observed=set()
        for row in data['records']:
            p,r=row['p'],row['sqrt2']
            self.assertEqual(r*r%p,2)
            observed.add((p,r))
            n=row['order']
            self.assertEqual(row['trace_mask'],row['expected'])
            colors=tuple(row['colors'])
            if n>3:
                self.assertEqual({value for seq,value in possibilities(n).items()
                                 if seq[:len(colors)]==colors},{row['trace_mask']})
            else:
                self.assertEqual(n,row['trace_mask'])
            self.assertEqual(bool(row['correction']),(p,r) in {(47,7),(223,15)})
        self.assertEqual(len(observed),44)
        self.assertEqual(len({p for p,r in observed}),22)
        prior=json.loads((DEST.parent/'theta_d194/matches.json').read_bytes())
        table={(r['p'],r['sqrt2']):r['trace_mask'] for r in data['records']}
        self.assertEqual(len(prior['records']),28)
        for r in prior['records']:
            self.assertEqual(table[r['p'],r['root']],r['hits'][0][1])
