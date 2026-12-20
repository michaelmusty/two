"""Cubic character on pairs of projective lines. A local pilot, not a certificate."""
from collections import Counter
import json

import gmpy2 as g
from archive191 import N,P,SLOPES,load
from bounds190 import recover
from binary194 import GAMMA,INF,INV,MUL,LOG,REPS,detexp
from discriminant193 import SOURCE,DIGEST,integral
from polynomial188 import representatives
from trace187 import FROB,frobenius,mul,save_once,trace

DEST=SOURCE.parent.parent/'theta_d195'


def omega(n):
    z=next(r for r in range(2,P) if (r*r+r+1)%P==0)
    d=1
    while d<n:
        d=min(2*d,n)
        m=P**d
        z=(z-(z*z+z+1)*pow(2*z+1,-1,m))%m
    assert (z*z+z+1)%P**n==0 and z%P!=1
    return z


def buckets(values,n):
    """Sums for the three scalar classes on each of 17 representative lines."""
    m=P**n
    u,v=SLOPES
    inv=INV[u^v]
    where={}
    for i in REPS:
        for j,t in enumerate(FROB if i not in (0,INF) else [1]):
            h=i if i==INF else MUL[i][INV[MUL[t][t]]]
            assert h not in where
            where[h]=(i,(-j)%17)
    assert len(where)==257 and LOG[2]%3==0
    bins={i:[[[0]*17 for _ in range(17)] for c in range(3)] for i in REPS}
    counts=Counter()
    for (a,b),z in values.items():
        x=MUL[inv][b^MUL[v][a]]
        y=a^x
        # In these coordinates the vector is (x,y^16).
        t=GAMMA[16*LOG[y]%255] if y else 0
        h=INF if not x else MUL[t][INV[x]]
        c=LOG[x or t]%3
        i,j=where[h]
        if i in (0,INF):
            z=[trace(z)]+[0]*16
        bins[i][c][j]=[a+b for a,b in zip(bins[i][c][j],z)]
        counts[i,c]+=17 if i in (0,INF) else 1
    assert len(counts)==51 and set(counts.values())=={85}
    sigma=frobenius(n)
    def combine(parts):
        v=[0]*17
        for z in reversed(parts):
            v=[(a+b)%m for a,b in zip(z,sigma(v))]
        return v
    splits={i:[combine(row) for row in bins[i]] for i in REPS}
    for i,r in zip(REPS,representatives(values,u,v,n)):
        assert [sum(row)%m for row in zip(*splits[i])]==r
    return splits


def expand(splits,z,s,n):
    """At i use e_i=(1,i), except e_infinity=(0,1)."""
    m=g.mpz(P**n)
    sigma=frobenius(n)
    alpha,w={},{}
    for i,parts in splits.items():
        a=[s*sum(col)%m for col in zip(*parts)]
        b=[s*(x-v+z*(y-v))%m for x,y,v in zip(*parts)]
        for t in FROB if i not in (0,INF) else [1]:
            j=INF if i==INF else MUL[i][INV[MUL[t][t]]]
            alpha[j],w[j]=a,b
            a,b=sigma(a),sigma(b)
        assert a==alpha[i] and b==w[i]
    assert len(alpha)==len(w)==257
    return alpha,w


def pilot(splits,z,s,n):
    m=g.mpz(P**n)
    a,w=expand(splits,z,s,n)
    assert all(any(x%P for x in row) for row in w.values())
    third={i:mul(w[i],mul(w[i],w[i],m),m) for i in REPS}
    # Sum over the first point by a trace to the base ring.
    def total(rows):
        return int(sum(trace(v) if i not in (0,INF) else v[0] for i,v in rows.items())%m)
    def powers(A,B,d):
        out=[B]
        for j in range(d):
            out.append({i:mul(A[i],v,m) for i,v in out[-1].items()})
        return out
    result={f'a{k}':total(row) for k,row in enumerate(powers(a,third,2))}
    ph=powers(a,w,3)
    for k in range(2):
        left={}
        for i in REPS:
            parts=[[0]*17 for _ in range(3)]
            for j,b in ph[k].items():
                if j!=i:
                    c=detexp(i,j)
                    parts[c]=[u+v for u,v in zip(parts[c],b)]
            left[i]=[(u-t+z*(v-t))%m for u,v,t in zip(*parts)]
        for l in range(k,4-k):
            result[f'q{k}{l}']=total({i:mul(left[i],ph[l][i],m) for i in REPS})
    # A disjoint minor witnesses a nonconstant ratio. Check it without division.
    def pair(i,j):
        q=[x*pow(z,detexp(i,j),m)%m for x in mul(w[i],w[j],m)]
        b=mul(w[i],mul(w[i],w[i],m),m)
        c=mul(w[j],mul(w[j],w[j],m),m)
        assert mul(q,mul(q,q,m),m)==mul(b,c,m)
        return q
    r=GAMMA[1]
    left=mul(pair(INF,1),pair(0,r),m)
    right=mul(pair(INF,r),pair(0,1),m)
    assert left==[z*x%m for x in right] and any((x-y)%P for x,y in zip(left,right))
    return result


def main():
    values,source=load(N)
    splits=buckets(values,N)
    m=P**N
    z=omega(N)
    scale,_=integral()
    v=pilot(splits,g.mpz(z),scale,N)
    w=pilot(splits,g.mpz(m-1-z),scale,N)
    den=pow(2*z+1,-1,m)
    moments={}
    for key in v:
        y=(v[key]-w[key])*den%m
        x=(v[key]-z*y)%m
        assert (x+y*z*z-w[key])%m==0
        pair=[]
        for a in (x,y):
            r=recover(a,1,N,480)
            assert r is not None and r==recover(a,1,N,496),key
            pair.append(r)
        moments[key]=pair
        print(key,max(abs(t).bit_length() for c in pair for t in c))
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'moments.json',dict(polynomial=DIGEST,archive=source,
        precision=N,training=[480,496],scale=scale,omega=z%P,witness=[INF,0,1,GAMMA[1]],
        moments=moments))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
