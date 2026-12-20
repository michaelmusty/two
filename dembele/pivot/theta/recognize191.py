"""Bounded reconstruction over Q(sqrt(2)) with disjoint held-out digits."""
from functools import lru_cache
from math import gcd
import json

from archive191 import OLD, N, OUT, P, REDUCTION, SLOPES
from bounds190 import ROOT, entries, recover, reduce_pair, box
from verify188 import generator

TRAINS = {OLD:(180,197),N:(480,496)}
ALLOWANCE = 24


@lru_cache(None)
def known():
    low = json.loads((OUT/"recognition.json").read_text())
    traces = json.loads((ROOT/"traces.json").read_text())
    assert low["D"]==traces["scale"] and low["sha256"]==traces["sha256"]
    survivor, = low["line_squares"]
    assert tuple(survivor["slopes"])==SLOPES
    by_value = {r["residue"]:r["match"] for r in traces["recognition"]}
    h = [by_value[v] for v in traces["traces"]]
    return low["D"],low["S1"],low["S2"],survivor["match"],h


def agrees(z,match,n):
    x,y = match["numerator"]
    return (x+y*generator(n)[2]-int(z)*match["denominator"])%P**n==0


@lru_cache(None)
def scales(k):
    base = known()[0]**k
    return [(0,base)]+([(ALLOWANCE*k,base<<(ALLOWANCE*k))] if k>=3 else [])


def one(v,k,n):
    """Try D^k, then allow at most 24 additional powers of two per factor.

    Both training lengths must independently give the same answer, and
    both candidates are checked modulo 673^n. Remove redundant twos.
    """
    for extra,q in scales(k):
        a,b = TRAINS[n]
        value = recover(v,q,n,a)
        if value is None:
            continue
        assert recover(v,q,n,b)==value
        x,y = value
        g = gcd(x,y,1<<extra)
        return x//g,y//g,extra-(g.bit_length()-1)
    return None


def early(report):
    n = report["precision"]
    p,l = report["point_sums"],report["line_sums"]
    D,s1,s2,l2,_ = known()
    assert p[0]==l[0] and agrees(p[0],s1,n) and agrees(p[1],s2,n) and agrees(l[1],l2,n)
    def cubic(v):
        h = one(v,3,n)
        if h is None:
            return None
        x,y,e = h
        a,b,q = reduce_pair(x,y,D**3<<e)
        return dict(numerator=[a,b],denominator=q,extra_twos=e)
    return dict(precision=n,sha256=report["sha256"],training=list(TRAINS[n]),
                point_cube=cubic(p[2]),line_cube=cubic(l[2]))


def scan(pair,n):
    D,s1,_,l2,h = known()
    low = {(0,0,1):s1,(1,0,0):s1,(0,1,1):l2,(1,0,1):l2}
    low.update({(0,0,j):v for j,v in enumerate(h[:255],2)})
    counts,found,extra,heights = ([0]*6 for _ in range(4))
    samples = [[] for _ in range(6)]
    hits = []
    for s,i,j,k in entries():
        v = int(pair[s][i,j])
        counts[k] += 1
        z = one(v,k,n)
        if not k:
            assert v==257 and z==(257,0,0)
        elif k<=2:
            match = low.pop((s,i,j))
            assert z and agrees(v,match,n)
            assert reduce_pair(*z[:2],D**k)==match["numerator"]+[match["denominator"]]
        if z is None:
            if len(samples[k])<5:
                samples[k].append([s,i,j])
            continue
        found[k] += 1
        x,y,e = z
        extra[k] = max(extra[k],e)
        heights[k] = max(heights[k],max(abs(x),abs(y)).bit_length())
        hits.append(z)
    assert not low and sum(counts)==66306
    factor = max((extra[k]+k-1)//k for k in range(1,6))
    info = dict(training=list(TRAINS[n]),box_bits=[box(t)[-1] for t in TRAINS[n]],
                counts=counts,recognized=found,miss_examples=samples,
                extra_twos_max=extra,allowed_twos_per_factor=ALLOWANCE,
                bits_at_minimal_extra_twos=heights,base=D,scale=D<<factor)
    if found!=counts:
        return info,None
    # Column i is multiplied by scale^degree[i]. The weight gets one
    # further factor of scale, so the polynomial has roots scale*s_L.
    scaled = [(x<<(factor*k-e),y<<(factor*k-e)) for (_,_,_,k),(x,y,e) in zip(entries(),hits)]
    root = generator(n)[2]
    m = P**n
    powers = [pow(info["scale"],k,m) for k in range(6)]
    for (s,i,j,k),(x,y) in zip(entries(),scaled):
        assert (x+y*root-int(pair[s][i,j])*powers[k])%m==0
    return info,scaled
