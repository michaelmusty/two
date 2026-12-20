"""A smaller resolvent test for the projective action, using 17-point sublines."""
from collections import Counter
from itertools import combinations
from math import comb
from hashlib import sha256

from cross194 import DEST,DIGEST,INF,GAMMA,INV,MUL,M,N,P,label_roots
from bounds190 import recover
from trace187 import save_once,mul,trace,ONE


def sublines():
    sub={0,*GAMMA[::17]}
    assert len(sub)==16 and all((a^b) in sub and MUL[a][b] in sub for a in sub for b in sub)
    axes={tuple(sorted({t^MUL[a][u] for u in sub}))+ (INF,)
          for a in GAMMA[:17] for t in range(256)}
    assert len(axes)==272
    blocks=set(axes)
    for line in axes:
        if 0 not in line:
            blocks.update(tuple(sorted([t]+[INV[z]^t for z in line[:-1]])) for t in range(256))
    assert len(blocks)==4112
    return sorted(blocks)


def checks(blocks):
    counts=Counter(v for line in blocks for v in line)
    pairs=Counter(pair for line in blocks for pair in combinations(line,2))
    assert counts=={i:272 for i in range(257)}
    assert pairs=={k:17 for k in combinations(range(257),2)}
    seen=bytearray(257**3)
    for line in blocks:
        for a,b,c in combinations(line,3):
            slot=257*(257*a+b)+c
            assert not seen[slot]
            seen[slot]=1
    assert sum(seen)==comb(257,3)


def main():
    blocks=sublines()
    checks(blocks)
    roots,orbits,coeff=label_roots()
    sigma={a:b for row in orbits for a,b in zip(row,row[1:]+row[:1])}
    sigma.update({0:0,INF:INF})
    assert {tuple(sorted(sigma[i] for i in row)) for row in blocks}==set(blocks)
    values={line:tuple(sum(int(roots[i][j]) for i in line)%M for j in range(17))
            for line in blocks}
    nres=len({tuple(x%P for x in row) for row in values.values()})
    assert len(set(values.values()))==4112
    seen=set()
    counts=Counter()
    sums=[0]*6
    for line in blocks:
        if line in seen:
            continue
        row=values[line]
        path=[]
        x=line
        while x not in seen:
            path.append(x)
            seen.add(x)
            x=tuple(sorted(sigma[i] for i in x))
        assert x==line and len(path) in (1,17)
        counts[len(path)]+=1
        u=ONE
        for j in range(1,len(sums)):
            u=mul(u,row,M)
            if len(path)==1:
                assert not any(u[1:])
            sums[j]+=u[0] if len(path)==1 else trace(u)
    e=[1]
    for i in range(1,6):
        e.append(-sum(sums[j]*e[i-j] for j in range(1,i+1))*pow(i,-1,M)%M)
    assert e[1]==272*coeff[-2]%M
    result=[]
    for i,v in enumerate(e[1:],1):
        candidate=recover(v,1,N,480)
        assert candidate==recover(v,1,N,496) and candidate is not None
        assert max(abs(x).bit_length() for x in candidate)<=425*i
        result.append(candidate)
    print('Distinct block sums mod 673',nres,'of 4112. Orbits',counts)
    print('Bits of leading coefficients',[max(abs(x).bit_length() for x in c) for c in result])
    recipe=sha256(b''.join(x.to_bytes(2,'little') for line in blocks for x in line)).hexdigest()
    save_once(DEST/'sublines.json',dict(source=DIGEST,blocks_sha256=recipe,count=len(blocks),
                  through_point=272,through_pair=17,through_triple=1,distinct_mod_673=nres,
                  fixed=counts[1],length17=counts[17],training=[480,496],precision=N,
                  coefficients_below_leading=result))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
