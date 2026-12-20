"""Offline tests for D187. Use Sage's Python for the two LLL tests."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase,skipUnless
import importlib.util

from campaign187 import chunks
from chatelet187 import RESULTS, campaign_package, expected_data
from trace187 import N,P,FROB,GAMMA,label,point_sums,moments,frobenius,trace,mul
from worker187 import read_batch


class BatchTests(TestCase):
    def test_ranges(self):
        pilot = {(0,1),(0,2),(15,14),(15,15)}
        rest = list(chunks(pilot,16))
        seen = set(pilot)
        for k,i,j in rest:
            self.assertLessEqual(j-i+1,16)
            for z in range(i,j+1):
                self.assertNotIn((k,z),seen)
                seen.add((k,z))
        self.assertEqual(len(seen),3855)
        self.assertEqual(list(chunks(seen,16)),[])
        self.assertEqual(list(chunks(seen-{(1,1),(1,3)},16)),[(1,1,1),(1,3,3)])

    def test_record(self):
        e = expected_data()
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path/"meta.json").write_text(json.dumps({"k":0,"lo":1,"hi":2}))
            out = path/"values.txt"
            row = "V|213|1|1|0|1|1|2|3|6|"
            out.write_text(row+str(e["first"])+"\nV|213")
            self.assertEqual(len(read_batch(path,e,False)),1)
            for delta in (1,P):
                changed = list(e["first"])
                changed[0] += delta
                out.write_text(row+str(changed)+"\n")
                with self.assertRaises(AssertionError):
                    read_batch(path,e,False)

    def test_moments(self):
        d = expected_data()
        values = {}
        for k,rows in enumerate(d["residues"]):
            for i,(a,b,*z) in enumerate(rows,1):
                self.assertEqual(label(k,i),[a,b])
                values[a,b] = z
        self.assertEqual((len(FROB),len(GAMMA)),(17,255))
        pts = point_sums(values,1)
        self.assertEqual(pts,[401,626,554])
        table = json.loads((RESULTS/"weil_y_lines_d186.json").read_text())
        rows = moments(values,table,1,pts)
        self.assertEqual(rows,[v[:4] for v in table["results"]])

    def test_lifted_frobenius(self):
        f = frobenius(N)
        z = expected_data()["first"]
        m = P**N
        self.assertEqual(f(mul(z,z,m)),mul(f(z),f(z),m))
        tr = [0]*17
        w = z
        for _ in range(17):
            tr = [(a+b)%m for a,b in zip(tr,w)]
            w = f(w)
        self.assertEqual(w,z)
        self.assertEqual(tr,[trace(z)%m]+[0]*16)

    def test_manifest(self):
        files = campaign_package()
        for line in files["release.sha256"].decode().splitlines():
            h,name = line.split()
            self.assertEqual(h,sha256(files[name]).hexdigest())
        saved = RESULTS/"theta_d187/release.sha256"
        if saved.exists():
            self.assertEqual(saved.read_bytes(),files["release.sha256"])


@skipUnless(importlib.util.find_spec("sage"),"use sage -python for the LLL tests")
class ReconstructionTests(TestCase):
    def test_tower(self):
        from recognition187 import roots, POLYS, CONTROL_D, evaluate, rational, scaled
        for d in POLYS:
            x = roots(d,N)[0]
            m = P**N
            co = [(-1)**i*(2**117+3*i+7) for i in range(d)]
            v = evaluate(co,x,m)*pow(CONTROL_D,-1,m)%m
            for row in [scaled(v,d,x,P,N,180,CONTROL_D),rational(v,d,x,P,N,180)[0],
                        rational(v,d,x,P,N,180,CONTROL_D)[0]]:
                self.assertIsNotNone(row)
                self.assertEqual([c*CONTROL_D for c in row["numerator"]],
                                 [a*row["denominator"] for a in co])
            self.assertIsNone(scaled(v+P**180,d,x,P,N,180,CONTROL_D))
            self.assertIsNone(rational(v+P**180,d,x,P,N,180)[0])

    def test_real_packets(self):
        # Each D186 packet is recognized directly, without combining them.
        from recognize import load,sums
        from recognition187 import roots,rational,CONTROL_D
        n,values = load(sorted(RESULTS.glob("weil_256_*.txt")))
        x = next(x for x in roots(2,n,31) if x%31==8)
        for s,v in zip((1,-1),sums(values,n,1)[0]):
            row,_ = rational(v,2,x,31,n,110)
            self.assertIsNotNone(row)
            self.assertEqual(row["denominator"],CONTROL_D)
            self.assertEqual(row["numerator"],[338173199930902802349212417664593775128030//2,
                                              s*65001990744428654203970900932095812011520//2])
