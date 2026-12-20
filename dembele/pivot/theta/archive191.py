"""D191 precision-independent checks before any recognition or matrix calculation."""
from hashlib import sha256
import gzip
import json

import campaign191 as campaign
from chatelet191 import DEST
from correlations188 import OUT, SOURCE
from polynomial188 import representatives, norm_factor, product
from trace187 import P, N as OLD, label, point_sums, save_once

SLOPES = (132,203)
N = campaign.N
REDUCTION = P**OLD


def read_archive(path,ref,seed):
    values = {}
    m = P**N
    with gzip.open(path,"rt") as f:
        for line in f:
            k,i,a,b,z = json.loads(line)
            old = ref[k,i]
            assert [a,b]==old["label"]==label(k,i) and (a,b) not in values
            assert len(z)==17 and all(type(x) is int and 0<=x<m for x in z)
            assert [x%REDUCTION for x in z]==old["z"],(k,i)
            if (k,i) in seed:
                assert seed[k,i]["z"]==z
            values[a,b] = z
    assert len(values)==len(ref)==3855
    return values


def load(n):
    old = SOURCE/"values.jsonl.gz"
    previous = sha256(old.read_bytes()).hexdigest()
    assert previous==json.loads((DEST/"inputs.json").read_text())[campaign.ARCHIVE]
    ref = campaign.reference(old)
    if n==OLD:
        return {tuple(row["label"]):row["z"] for row in ref.values()},previous
    assert n==N
    path = DEST/"values.jsonl.gz"
    receipt = json.loads((DEST/"batches.json").read_text())
    assert receipt["precision"]==n and receipt["records"]==3855
    assert receipt["source"]==sha256((DEST/"inputs.json").read_bytes()).hexdigest()
    assert receipt["sha256"]==sha256(path.read_bytes()).hexdigest()
    h = sha256()
    with gzip.open(path,"rb") as f:
        for line in f:
            h.update(line)
    assert h.hexdigest()==receipt["plain_sha256"]
    seed = campaign.seeds(DEST/"seeds.json",ref)
    return read_archive(path,ref,seed),receipt["sha256"]


def preliminary(values,n,source):
    """Get all coefficients by direct norms, independently of the trace matrices."""
    old = json.loads((SOURCE/"moments.json").read_text())
    local = json.loads((OUT/"local257.json").read_text())
    assert n in (OLD,N) and tuple(local["slopes"])==SLOPES
    assert local["sha256"]==old["sha256"] and local["coefficient_order"]=="constant first"
    m = P**n
    points = point_sums(values,n)
    assert [t%REDUCTION for t in points]==old["point_sums"]
    roots = representatives(values,*SLOPES,n=n)
    assert [[x%REDUCTION for x in r] for r in roots]==local["root_representatives"]
    factors = [[-r[0]%m,1] for r in roots[:2]]+[norm_factor(r,m) for r in roots[2:]]
    coeff = product(factors,m)
    assert len(coeff)==258 and [x%REDUCTION for x in coeff]==local["coefficients"]
    lines = []
    for i in (1,2,3):
        lines.append((-i*coeff[-1-i]-sum(coeff[-1-j]*lines[i-j-1] for j in range(1,i)))%m)
    assert lines[0]==points[0]
    assert [x%REDUCTION for x in lines[1:]]==next(z for u,v,*z in old["lines"] if (u,v)==SLOPES)
    return dict(precision=n,sha256=source,slopes=list(SLOPES),point_sums=points,line_sums=lines,
                coefficient_order="constant first",coefficients=coeff)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    values,source = load(OLD)
    report = preliminary(values,OLD,source)
    print("All point and line moments and all 258 coefficients checked at 213 digits.")
