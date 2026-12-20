"""D191 offline controller and validation checks."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

import campaign191 as c
from chatelet191 import DEST, host, package


class ControllerTests(TestCase):
    def test_coverage(self):
        tasks = c.plan_first(c.SEEDS)
        self.assertEqual(len(tasks),8)
        self.assertEqual({(k,i) for k,lo,hi in tasks for i in range(lo,hi+1)},c.FIRST)
        self.assertEqual(len(c.FIRST|c.SEEDS),34)
        self.assertEqual(c.plan_first(c.FIRST-{(0,2),(0,4)}),[(0,2,2),(0,4,4)])
        self.assertEqual(sum(hi-lo+1 for k,lo,hi in c.chunks(c.FIRST|c.SEEDS,16)),3821)

    def test_admission(self):
        self.assertTrue(c.enough(38,[0]*7,4))
        self.assertFalse(c.enough(37,[0]*7,4))
        self.assertTrue(c.enough(11,[4]*7,4))
        self.assertFalse(c.enough(9,[4]*7,4))

    def test_resume(self):
        expected = {(0,i):dict(label=c.label(0,i),z=list(range(17))) for i in [2,3]}
        def record(i,delta):
            a,b = c.label(0,i)
            return (f"V|512|{i}|{a}|{b}|0|1|2|3|6|"+str([delta]+list(range(1,17)))+"\n").encode()
        meta = dict(k=0,lo=2,hi=3,source="test")
        data = record(2,c.P**213)
        self.assertEqual(len(c.rows(data+b"V|512|3",meta,expected)),1)
        self.assertEqual(len(c.rows(data+record(3,0),meta,expected,True)),2)
        for bad in (data+b"V|512|3",data+data,record(2,c.P**212)+record(3,0),
                    record(2,c.P**512)+record(3,0),record(3,0)+data):
            with self.assertRaises(AssertionError):
                c.rows(bad,meta,expected,True)
        with TemporaryDirectory() as tmp:
            run = Path(tmp)
            c.save_once(run/"meta.json",meta)
            (run/"values.txt").write_bytes(data+record(3,0))
            c.save_once(run/"verified.json",dict(count=2,sha256="bad",exit=0,done=True))
            with self.assertRaises(AssertionError):
                c.read_run(run,expected,"test")

    def test_release(self):
        files = package()
        for name in ("inputs.json","seeds.json","release.sha256"):
            self.assertEqual(files[name],(DEST/name).read_bytes())
        ref = c.reference(host.RESULTS/"theta_d187/values.jsonl.gz")
        done = c.seeds(DEST/"seeds.json",ref)
        self.assertEqual(done.keys(),c.SEEDS)
        self.assertEqual(done[15,15]["original_precision"],672)
        self.assertEqual(done[0,1]["original_precision"],512)


class PrecisionTests(TestCase):
    def test_high_archive(self):
        import gzip
        from archive191 import read_archive
        ref = c.reference(host.RESULTS/"theta_d187/values.jsonl.gz")
        seed = c.seeds(DEST/"seeds.json",ref)
        # Synthetic high digits exercise the format and reduction checks only.
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"rows.gz"
            with gzip.open(path,"wt",compresslevel=1) as out:
                for (k,i),old in ref.items():
                    row = seed.get((k,i),old)
                    z = list(row["z"])
                    if (k,i)==(0,2):
                        z[0] += c.P**511
                    out.write(json.dumps([k,i,*row["label"],z])+"\n")
            values = read_archive(path,ref,seed)
            self.assertEqual(values[1,0],seed[0,1]["z"])
            self.assertEqual(values[tuple(c.label(0,2))][0]//c.P**511,1)
            with gzip.open(path,"at") as out:
                out.write(json.dumps([0,1,1,0,seed[0,1]["z"]])+"\n")
            with self.assertRaises(AssertionError):
                read_archive(path,ref,seed)

    def test_dyadic(self):
        from recognize191 import one,known,ALLOWANCE
        from verify188 import generator
        m = c.P**512
        r = generator(512)[2]
        D = known()[0]
        for k in (3,4,5):
            for e in (0,1,9,ALLOWANCE*k):
                x,y = (1<<(396*k))+11,-(1<<(398*k))+2
                v = (x+y*r)*pow(D**k<<e,-1,m)%m
                self.assertEqual(one(v,k,512),(x,y,e))
                self.assertIsNone(one((v+c.P**480)%m,k,512))
            self.assertIsNone(one(pow(D**k<<(ALLOWANCE*k+1),-1,m),k,512))

    def test_pair_cache(self):
        from sage.all import ZZ,matrix
        from matrix191 import read_pair,write_pair
        pair = matrix(ZZ,257),matrix(ZZ,257)
        pair[0][88,254] = pair[0][254,88] = c.P**512-1
        pair[1][256,256] = c.P**490
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"cache"
            write_pair(path,pair,512)
            self.assertEqual(read_pair(path,512),pair)
            with path.open("ab") as f:
                f.write(b"0")
            with self.assertRaises(AssertionError):
                read_pair(path,512)

    def test_irreducibility(self):
        from pencil191 import irreducible_reduction
        # X^2-3 and X^2-1 over Q(sqrt(2)).
        self.assertTrue(irreducible_reduction([(-3,0,1),(0,0,1),(1,0,1)],80))
        self.assertIsNone(irreducible_reduction([(-1,0,1),(0,0,1),(1,0,1)],80))

    def test_full_scaling(self):
        # Synthetic higher moments. Keep all 260 known low-degree entries
        # and force an extra denominator of 2^7 in each degree above two.
        from recognize191 import known,scan
        from bounds190 import entries
        from verify188 import generator
        D,s1,_,l2,h = known()
        m = c.P**512
        r = generator(512)[2]
        def specialize(match):
            a,b = match["numerator"]
            return (a+b*r)*pow(match["denominator"],-1,m)%m
        lo = {(0,0,0):257,(0,0,1):specialize(s1),(1,0,0):specialize(s1),
              (0,1,1):specialize(l2),(1,0,1):specialize(l2)}
        lo.update({(0,0,j):specialize(x) for j,x in enumerate(h[:255],2)})
        pair = {},{}
        upper = {k:((1<<(401*k))+r)*pow(D**k<<7,-1,m)%m for k in range(3,6)}
        for s,i,j,k in entries():
            pair[s][i,j] = lo[s,i,j] if k<=2 else upper[k]
        summary,pairs = scan(pair,512)
        self.assertEqual(summary["scale"],D*8)
        self.assertEqual(summary["recognized"],summary["counts"])
        self.assertEqual(len(pairs),66306)
        for (_,_,_,k),z in zip(entries(),pairs):
            if k>=3:
                self.assertEqual(z,(1<<(401*k+3*k-7),1<<(3*k-7)))

    def test_reductions(self):
        from verify191 import factor_test,local_type,reduction
        from verify188 import generator
        from sage.all import GF, PolynomialRing
        self.assertEqual(local_type()["degrees"],[1,1]+[17]*15)
        # Exact local cancellation with denominator divisible by 673.
        a,b,t = generator(1)
        h = generator(513)[2]
        self.assertEqual(reduction((a,b,c.P),512),(a+b*h)//c.P%(c.P**512))
        with self.assertRaises(AssertionError):
            reduction((a+1,b,c.P),512)
        R = PolynomialRing(GF(7),"x")
        f = R.irreducible_element(257)
        self.assertEqual(factor_test(f.list(),7,257,0),[257])
        with self.assertRaises(AssertionError):
            factor_test((R.gen()**257-1).list(),7,257,0)


class BackupTests(TestCase):
    def test_interrupted_and_corrupted(self):
        from hashlib import sha256
        from unittest.mock import patch
        import backup191 as b
        key = (0,2)
        a,d = c.label(*key)
        def line(x):
            return (f"V|512|2|{a}|{d}|0|1|2|3|6|"+str([x]+[0]*16)+"\n").encode()
        data = line(c.P**213)
        name = "00_002_005_0123456789"
        meta = dict(source="source",pid=100,k=0,lo=2,hi=5)
        record = [meta,len(data),sha256(data).hexdigest(),None]
        info = dict(source="source",runs={name:record})
        with TemporaryDirectory() as td,patch.object(b,"BACKUP",Path(td)):
            path = Path(td)/"runs"/name/"values.txt"
            path.parent.mkdir(parents=True)
            path.write_bytes(data+b"V|512|3|append interrupted")
            target = Path(td)/"recover"
            b.restore_runs(target,info)
            recovered = target/"runs"/name
            self.assertEqual((recovered/"values.txt").read_bytes(),data)
            self.assertEqual(json.loads((recovered/"meta.json").read_text())["archived_pid"],100)
            # The difference disappears modulo 673^213. Only the new digest catches it.
            changed = line(2*c.P**213)
            expected = {key:dict(label=[a,d],z=[0]*17)}
            self.assertEqual(len(c.rows(changed,meta,expected)),1)
            path.write_bytes(changed)
            with self.assertRaises(AssertionError):
                b.restore_runs(Path(td)/"corrupt",info)
            path.write_bytes(data[:-1])
            with self.assertRaises(AssertionError):
                b.restore_runs(Path(td)/"truncated",info)
