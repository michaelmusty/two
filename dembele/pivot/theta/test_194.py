"""Check the combinatorics, local trace sums, and negative controls."""
from hashlib import sha256
from itertools import product,permutations
import json
from unittest import TestCase
import numpy as np
from sage.all import GF,PolynomialRing

from cross194 import bins,classes,orbit,grouped,INF,DEST
from match194 import choices,traces,mask


class QuarticTests(TestCase):
    def test_labels(self):
        labels,index=classes()
        self.assertEqual([len(grouped(labels,index,d)) for d in (1,2,4,8)],[8,15,27,43])
        self.assertEqual(orbit(52),{52,53})
        self.assertEqual(mask('t^8 + t^4 + t^3 + t + 1'),283)

    def test_switch_witness(self):
        labels,index=classes()
        def slot(a,b,c,d):
            mul,z=bins(a,b,[c,d],index)
            return mul[c][z[d]]
        pairs=((INF,2),(0,3),(1,4),(52,5))
        special=[]
        for row in product(*pairs):
            self.assertEqual({slot(*p) for p in permutations(row)},{slot(*row)})
            if slot(*row)==index[52]:
                special.append(row)
        self.assertEqual(special,[(INF,0,1,52)])

    def test_sublines(self):
        from sage.all import QuadraticField
        from discriminant193 import integral
        import sublines194 as sub
        blocks=sub.sublines()
        sub.checks(blocks)
        report=json.loads((DEST/'sublines.json').read_bytes())
        self.assertEqual(report['distinct_mod_673'],len(blocks))
        self.assertEqual((report['fixed'],report['length17']),(15,241))
        self.assertEqual(report['blocks_sha256'],sha256(b''.join(
            x.to_bytes(2,'little') for line in blocks for x in line)).hexdigest())

        # Check the putative coefficients as exact pairs, independently of
        # the lifts. In the fourth moment each four-set lying on a subline
        # contributes once, precisely when the cross ratio lies in F16.
        K=QuadraticField(2,'w')
        def value(pair):
            return K(int(pair[0]))+K.gen()*int(pair[1])
        def powers(c):
            s=[K(0)]
            for i in range(1,5):
                s.append(-i*c[i]-sum(c[j]*s[i-j] for j in range(1,i)))
            return s
        _,poly=integral()
        f=[value(v) for v in poly[::-1][:5]]
        g=[K(1)]+[value(v) for v in report['coefficients_below_leading']]
        s=powers(f)
        t=powers(g)
        quartics=json.loads((DEST/'quartics.json').read_bytes())['orbits']['2']
        u=sum(value(row['integral']) for row in quartics if row['labels'][0] in sub.GAMMA[::17])
        self.assertEqual(t[1],272*s[1])
        self.assertEqual(t[2],272*s[2]+34*f[2])
        self.assertEqual(t[3],272*s[3]+51*(s[1]*s[2]-s[3])-6*f[3])
        self.assertEqual(t[4],272*s[4]+68*(s[1]*s[3]-s[4])+51*(s[2]**2-s[4])
                         +12*(f[2]*s[2]-s[1]*s[3]+s[4])+24*u)

    def test_trace_and_relabelling(self):
        # Direct finite field multiplication, independently of the
        # Hankel computation. At 31 both allowed orbit lengths occur.
        from discriminant193 import integral
        _,poly=integral()
        labels,index=classes()
        for n,r in [(255,8),(257,23)]:
            f=PolynomialRing(GF(31),'x')([(int(a%31)+r*int(b%31))%31 for a,b in poly])
            options,indices=choices(n,labels,index)
            self.assertEqual(len(options),32)
            values=traces(f,31,n,indices)
            fac=list(f.factor())
            h,=[g for g,k in fac if g.degree()==n]
            X=f.parent().gen()
            roots=[X]
            for j in range(n-1):
                roots.append(pow(roots[-1],31,h))
            roots.extend(f.parent()(a) for a in sorted(int(-g[0]) for g,k in fac if g.degree()==1))
            ii,jj,kk,short=indices
            samples=[0,911,13001,len(ii)-1]+list(np.flatnonzero(short))
            for j in samples:
                u=roots[0]*roots[ii[j]]*roots[jj[j]]*roots[kk[j]]%h
                t=u
                for _ in range(n-1):
                    t=(pow(t,31,h)+u)%h
                self.assertLessEqual(t.degree(),0)
                self.assertEqual(int(t[0]),int(values[j])*(3 if short[j] else 1)%31)

    def test_reports(self):
        q=(DEST/'quartics.json').read_bytes()
        m=json.loads((DEST/'matches.json').read_bytes())
        self.assertEqual(sha256(q).hexdigest(),m['quartics_sha256'])
        self.assertEqual(len(m['records']),28)
        self.assertEqual(len({r['p'] for r in m['records']}),18)
        for row in m['records']:
            self.assertEqual([h[1] for h in row['hits']],[row['expected']])
        data=json.loads(q)
        self.assertEqual([sum(r['integral'] is not None for r in data['orbits'][str(d)])
                          for d in (1,2,4,8)],[8,15,3,3])
