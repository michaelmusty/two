"""Exact recognition box for the proposed D190 precision. Standard Python.

The 512-digit checks here use constructed controls, not additional lifts.
"""
from functools import lru_cache
from math import gcd
import json

from verify188 import generator
from trace187 import N, P, save_once
from chatelet187 import RESULTS

ROOT = RESULTS/"theta_d190"
OLD = RESULTS/"theta_d188"
DEGREES = (0,1)+(2,)*255


@lru_cache(None)
def box(train):
    a,b,_ = generator(train)
    m = P**train
    norm = a*a-2*b*b
    assert abs(norm)==m
    bits = ((m-1)//(2*(abs(a)+2*abs(b)))).bit_length()-1
    assert 2*(1<<bits)*(abs(a)+2*abs(b))<m
    return a,b,m,norm//m,bits


@lru_cache(None)
def modulus(n):
    return P**n


def recover(v,q,n,train):
    """Recover a pair before gcd cancellation, or return None for a miss."""
    assert 0<train<n and q>0 and q%P
    a,b,m,sign,bits = box(train)
    w = (v*q)%m
    i = (sign*a*w+m//2)//m
    j = (-sign*b*w+m//2)//m
    x,y = w-a*i-2*b*j,-b*i-a*j
    if max(abs(x),abs(y)).bit_length()>bits:
        return None
    if (x+y*generator(n)[2]-v*q)%modulus(n):
        return None
    return x,y


def reduce_pair(x,y,q):
    g = gcd(x,y,q)
    return [x//g,y//g,q//g]


def entries():
    """Upper triangles of B,C, with the extra factor of a for C."""
    for shift in range(2):
        for i,left in enumerate(DEGREES):
            for j in range(i,257):
                yield shift,i,j,left+DEGREES[j]+shift


def reconstruct(B,C,n,train,scale):
    """Yield integral coordinates for the full pair, with column i scaled
    by scale^degree[i] and the polynomial generator by scale. A single miss
    aborts reconstruction. An incomplete stream cannot give a polynomial.
    """
    powers = [scale**k for k in range(6)]
    for shift,i,j,k in entries():
        v = int((B,C)[shift][i,j])
        pair = recover(v,powers[k],n,train)
        if pair is None:
            raise ValueError(f"reconstruction failed in matrix {shift}, row {i}, column {j}, degree {k}")
        yield shift,i,j,k,pair


def measured():
    source = json.loads((OLD/"recognition.json").read_text())
    data = json.loads((ROOT/"traces.json").read_text())
    moments = json.loads((RESULTS/"theta_d187/moments.json").read_text())
    assert data["sha256"]==source["sha256"]==moments["sha256"]
    D = data["scale"]
    assert D==source["D"]
    s1 = moments["point_sums"][0]
    l2 = next(z for u,v,z,_ in moments["lines"] if (u,v)==(132,203))
    known = {row["residue"]:row["match"] for row in data["recognition"]}
    known[s1] = source["S1"]
    known[l2] = source["line_squares"][0]["match"]
    known[257] = dict(numerator=[257,0],denominator=1)
    low = {(0,0,0):257,(0,0,1):s1,(0,1,1):l2,(1,0,0):s1,(1,0,1):l2}
    for j,v in enumerate(data["traces"][:255],2):
        low[0,0,j] = v
    counts,heights = [0]*6,[0]*3
    for shift,i,j,k in entries():
        counts[k] += 1
        if k>2:
            continue
        v = low.pop((shift,i,j))
        t = known[v]
        q = D**k
        z = recover(v,q,N,180)
        assert z==recover(v,q,N,197) and z is not None
        assert reduce_pair(*z,q)==t["numerator"]+[t["denominator"]]
        heights[k] = max(heights[k],max(map(abs,z)).bit_length())
    assert not low and sum(counts)==257*258
    return dict(sha256=data["sha256"],entries_per_degree=counts,
                observed_scaled_bits_through_degree_2=heights)


def check_precision():
    """Exercise both signs on the edge of the exact box, including the
    held-out check. The deliberately perturbed residues are only test data.
    """
    n = 512
    train = 480
    bits = box(train)[-1]
    assert bits==2252
    root = generator(n)[2]
    m = modulus(n)
    D = json.loads((ROOT/"traces.json").read_text())["scale"]
    # Allow up to 24 extra dyadic powers per factor in this calibration.
    scale = D*2**24
    count = 0
    for k in range(1,6):
        q = scale**k
        for x,y in ((2**bits-1,-2**bits+1),(-2**bits+1,2**bits-1)):
            v = (x+y*root)*pow(q,-1,m)%m
            assert recover(v,q,n,train)==recover(v,q,n,496)==(x,y)
            assert recover(v+P**train,q,n,train) is None
            count += 1
        assert recover(2**bits*pow(q,-1,m)%m,q,n,train) is None
    return dict(precision=n,training=[train,496],bits=[bits,box(496)[-1]],
                extra_twos_per_factor=24,constructed_boundary_pairs=count)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    report = dict(measured=measured(),planned=check_precision())
    print(report)
    save_once(ROOT/"bounds.json",report)
