"""Offline check of the released scripts and D187 run. Python 3, no network."""
import argparse
import ast
import gzip
from hashlib import sha256
import json

from chatelet187 import RESULTS,campaign_package
from recognize import mul as multiply
from trace187 import PHI, read_values, moments
from worker187 import N, P, MOD

ROOT = RESULTS/"theta_d187"


def check_match(entry,v):
    d = entry["degree"]
    b = entry["root"]
    hit = entry.get("match",entry)
    if hit is None:
        return
    den = hit["denominator"]
    co = hit["numerator"]
    assert 0<entry["train"]<N and len(co)==d and den>0 and den%P
    # Lift the embedding one digit at a time, independently of the Newton code.
    def poly(x):
        if d==1:
            return x
        i = 1
        while i<d:
            x = x*x-2
            i *= 2
        return x

    assert poly(b)%P==0
    der = pow((poly(b+P)-poly(b))//P,-1,P)
    q = P
    for _ in range(1,N):
        b += (-der*(poly(b)//q)%P)*q
        q *= P
    assert poly(b)%MOD==0
    assert (sum(a*b**i for i,a in enumerate(co))-den*v)%MOD==0


def verify(fast=False):
    files = campaign_package()
    for name in ("inputs.json","release.sha256"):
        assert files[name]==(ROOT/name).read_bytes()
    print("Release and input manifest match the checkout.")
    def read(name):
        return json.loads((ROOT/name).read_text())
    data = ROOT/"values.jsonl.gz"
    report = read("batches.json")
    digest = sha256(data.read_bytes()).hexdigest()
    assert report["sha256"]==digest and report["source"]==sha256(files["batch.m"]).hexdigest()
    assert report["plain_sha256"]==sha256(gzip.decompress(data.read_bytes())).hexdigest()
    values = read_values(data,json.loads(files["expected.json"]))
    for line in (ROOT/"test_2.txt").read_text().splitlines():
        parts = line.split("|")
        row = values[int(parts[3]),int(parts[4])]
        assert [x%P**2 for x in row]==ast.literal_eval(parts[-1])
    print("All 3855 records and labels, all residues, both 2-digit records and the 213-digit control agree.")
    points = read("points.json")
    assert points["sha256"]==digest and points["precision"]==N
    # Independent convolution and integral power sums of the defining polynomial.
    traces = [17]
    for j in range(1,17):
        traces.append(-j*PHI[17-j]-sum(PHI[17-i]*traces[j-i] for i in range(1,j)))
    sums = [0]*3
    for z in values.values():
        w = z
        for i in range(3):
            sums[i] += sum(a*b for a,b in zip(w,traces))
            if i<2:
                w = multiply(w,z,PHI,MOD)
    sums = [s%MOD for s in sums]
    assert sums==points["point_sums"] and [s%P for s in sums]==[401,626,554]
    t = read("first_trace.json")
    assert t["sha256"]==digest and len(t["trials"])==60
    for entry in t["trials"]:
        check_match(entry,sums[0])
    print("First three power sums and all reported first-trace congruences verified.")
    higher = read("moments.json")
    assert all(higher[k]==v for k,v in points.items())
    base = json.loads(files["lines186.json"])
    assert [[u,v,a%P,b%P] for u,v,a,b in higher["lines"]]==[r[:4] for r in base["results"]]
    if not fast:
        assert moments(values,base,N,sums)==higher["lines"]
        print("All 136 pairs of line moments recomputed modulo 673^213.")
    raw = {(u,v):(a,b) for u,v,a,b in higher["lines"]}
    hits = read("recognition.json")
    assert hits["sha256"]==digest
    for z,entries in zip(sums[1:],hits["point_matches"]):
        for entry in entries:
            check_match(entry,z)
    for line in hits["line_matches"]:
        for z,entries in zip(raw[tuple(line["slopes"])],line["matches"]):
            for entry in entries:
                check_match(entry,z)
    print("All reported higher moment congruences verified.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap=argparse.ArgumentParser()
    ap.add_argument("--fast",action="store_true",help="Skip full-precision line moment recomputation.")
    verify(ap.parse_args().fast)
