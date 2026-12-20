"""Quartic cross-ratio sums at 673, with the D188 labels. Evidence only."""
from itertools import combinations
from math import comb
import json
import time
import gmpy2 as g

from archive191 import N,P,SLOPES,load
from bounds190 import box,recover
from correlations188 import MUL,trace_row
from discriminant193 import SOURCE,DIGEST,integral
from polynomial188 import representatives,norm_factor,product
from trace187 import GAMMA,frobenius,mul,save_once
from verify188 import generator

DEST=SOURCE.parent.parent/'theta_d194'
INF=256
INV=[0]+[MUL[i].index(1) for i in range(1,256)]
M=P**N
# A packed coefficient can receive at most 12 times every pair.
WIDTH=(M.bit_length()+20+7)//8


def orbit(t):
    assert t not in (0,1)
    return frozenset((t,t^1,INV[t],INV[t]^1,INV[t^1],INV[t^1]^1))


def classes():
    labels=sorted({min(orbit(t)) for t in range(2,256)})
    assert len(labels)==43
    index={r:i for i,t in enumerate(labels) for r in orbit(t)}
    return labels,index


def grouped(labels,index,power):
    def step(i):
        r=labels[i]
        for _ in range(power):
            r=MUL[r][r]
        return index[r]
    result=[]
    seen=set()
    for i in range(len(labels)):
        if i in seen:
            continue
        group=[]
        j=i
        while j not in seen:
            group.append(j)
            seen.add(j)
            j=step(j)
        assert j==i
        result.append(group)
    return result


def label_roots():
    s,poly=integral()
    values,source=load(N)
    assert source==json.loads(SOURCE.read_bytes())['source']
    rr=representatives(values,*SLOPES,n=N)
    # Check all 257 scaled roots as a product of linear and norm factors.
    rr=[[(int(x)*s)%M for x in row] for row in rr]
    factors=[[(-v[0])%M,1] for v in rr[:2]]+[norm_factor(v,M) for v in rr[2:]]
    t=generator(N)[2]
    coeff=[(int(a)+int(b)*t)%M for a,b in poly]
    assert product(factors,M)==coeff
    sigma=frobenius(N)
    roots={0:rr[0],INF:rr[1]}
    orbits=[]
    for k,v in enumerate(rr[2:]):
        # The old exponent is log(y_old)-16 log(x).  In the new
        # coordinates the projective slope is y_old^16 / x.
        a=GAMMA[16*k%255]
        row=[]
        for _ in range(17):
            assert a not in roots
            roots[a]=v
            row.append(a)
            v=sigma(v)
            a=MUL[MUL[INV[2]][INV[2]]][a]
        assert a==row[0] and v==rr[k+2]
        orbits.append(row)
    assert len({tuple(x%P for x in v) for v in roots.values()})==257
    return {i:tuple(map(g.mpz,v)) for i,v in roots.items()},orbits,coeff


def pack(v):
    return g.mpz.from_bytes(b''.join(x.to_bytes(WIDTH,'little') for x in v),'little')


def unpack(a):
    buf=a.to_bytes(17*WIDTH,'little')
    return [g.mpz.from_bytes(buf[j:j+WIDTH],'little') for j in range(0,len(buf),WIDTH)]


def bins(a,b,others,index):
    # Coordinate z -> (z-a)/(z-b). Only its ratios matter.
    lookup={}
    for c in others:
        u=1 if c==INF or a==INF else c^a
        v=1 if c==INF or b==INF else c^b
        lookup[c]=MUL[u][INV[v]]
    binid={k:index.get(k,-1) for k in range(256)}
    return {c:[binid[x] for x in MUL[INV[z]]] for c,z in lookup.items()},lookup


def quartics(roots,orbits,labels,index):
    start=time.monotonic()
    m=g.mpz(M)
    table=[[None]*257 for _ in range(257)]
    for i,j in combinations(range(257),2):
        table[i][j]=table[j][i]=pack(mul(roots[i],roots[j],m))
    print('Pair table',round(time.monotonic()-start,1),'seconds',flush=True)
    total=[g.mpz(0) for t in labels]
    counts=[0 for t in labels]
    # Each 4-set has a free orbit of length 17. Choose one of its
    # members on the earliest moving point orbit and rotate that point
    # to the representative. With k choices give each weight 12/k.
    for h,row in enumerate(orbits):
        a=row[0]
        others=row[1:]+sum(orbits[h+1:],[])+[0,INF]
        for i,b in enumerate(others[:-2]):
            rest=others[i+1:]
            look,z=bins(a,b,rest,index)
            form=trace_row(unpack(table[a][b]))
            sums=[g.mpz(0) for _ in labels]
            for j,c in enumerate(rest[:-1]):
                loc=look[c]
                line=table[c]
                before=1+int(i<16)+int(i+j+1<16)
                edge=max(j+1,15-i)
                for d in rest[j+1:edge]:
                    slot=loc[z[d]]
                    w=12//(before+1)
                    sums[slot]+=w*line[d]
                    counts[slot]+=w
                w=12//before
                for d in rest[edge:]:
                    slot=loc[z[d]]
                    sums[slot]+=w*line[d]
                    counts[slot]+=w
            for slot,x in enumerate(sums):
                if x:
                    total[slot]+=sum(u*v for u,v in zip(form,unpack(x)))
        print('Orbit',h+1,'of 15',round(time.monotonic()-start,1),'seconds',flush=True)
    assert sum(counts)*17==12*comb(257,4)
    assert all(c*17*24==12*(257*256*255)*len(orbit(t)) for t,c in zip(labels,counts))
    return [int(x*pow(12,-1,M)%m) for x in total]


def check(total,coeff):
    assert sum(total)%M==coeff[-5]
    labels,index=classes()
    report={}
    for exponent in (1,2,4,8):
        answer=[]
        for slots in grouped(labels,index,exponent):
            v=sum(total[i] for i in slots)%M
            t=recover(v,1,N,384)
            assert recover(v,1,N,448)==t
            if t:
                assert max(abs(x).bit_length() for x in t)<=1660
            answer.append(dict(labels=[labels[i] for i in slots],integral=t))
        print('Squaring exponent',exponent,'recognized',sum(x['integral'] is not None for x in answer),'of',len(answer))
        report[str(exponent)]=answer
    return dict(source=DIGEST,prime=P,precision=N,scale=integral()[0],training=[384,448],
                capacity_bits=[box(k)[4] for k in (384,448)],labels=labels,quartics=total,orbits=report)


def main():
    DEST.mkdir(exist_ok=True)
    labels,index=classes()
    roots,orbits,coeff=label_roots()
    print('257 labelled roots checked',flush=True)
    total=quartics(roots,orbits,labels,index)
    report=check(total,coeff)
    save_once(DEST/'quartics.json',report)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
