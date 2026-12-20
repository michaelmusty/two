"""Local comparison and exact Chebotarev density in the distinct-field case."""
from collections import Counter,defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from math import lcm
from pathlib import Path

from binary194 import MUL,minimal
from trace187 import save_once

RESULTS=Path(__file__).resolve().parent.parent/'results'
DEST=RESULTS/'theta_d199'


def trace_counts():
    q=256
    roots=Counter()
    for x in range(1,q):
        inverse=MUL[x].index(1)
        roots[x^inverse]+=1
    assert roots[0]==1 and len(roots)==128
    # Count matrices [a,b;c,t+a] of determinant one, so b*c=1+a*(t+a).
    # There are 2q-1 solutions for zero on the right and q-1 otherwise.
    C=Counter()
    for t in range(q):
        hits=sum(MUL[x][t^x]==1 for x in range(q))
        assert hits==roots[t]
        C[minimal(t)]+=q*(q-1)+q*hits
    assert sum(C.values())==q*(q*q-1)
    return C


def report():
    C=trace_counts()
    S=sum(C.values())
    prob=Fraction(sum(k*k for k in C.values()),S**2)
    order_match=prob**2
    raw=(RESULTS/'theta_d198/traces.json').read_bytes()
    groups=defaultdict(list)
    for row in json.loads(raw)['records']:
        assert row['expected']==row['trace_mask'] and row['trace_mask'] in C
        groups[row['p']].append(row)
    split=[]
    degrees={}
    for p,pair in groups.items():
        x,y=pair
        d=x['d']
        assert x['sqrt2']+y['sqrt2']==p and d==y['d']
        k=d*lcm(x['order'],y['order'])
        assert pow(p,d,32) in (1,31)
        assert all(pow(p,j,32) not in (1,31) for j in range(1,d))
        if d==1:
            split.append(p)
        degrees[str(p)]=k
    assert len(degrees)==22 and len(split)==19
    return dict(trace_sha256=sha256(raw).hexdigest(),order=S,
                trace_mask_counts={str(m):C[m] for m in sorted(C)},
                one_factor=[prob.numerator,prob.denominator],
                both_factors=[order_match.numerator,order_match.denominator],
                split_primes=split,residue_degrees=degrees)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj=report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'comparison.json',obj)
    print('Conditional density among split primes',obj['both_factors'],float(Fraction(*obj['both_factors'])))
    print('Split sample',obj['split_primes'])
    print('Class sizes grouped by trace minimal polynomial',Counter(obj['trace_mask_counts'].values()))
