"""The script-12 finite field, cyclic projective actions and determinant colors."""
import re

from trace187 import GAMMA,label_product

INF=256
MUL=[bytes(label_product(a,b) for b in range(256)) for a in range(256)]
INV=[0]+[MUL[i].index(1) for i in range(1,256)]
LOG={a:i for i,a in enumerate(GAMMA)}
REPS=[0,INF]+[GAMMA[16*r%255] for r in range(15)]


def detexp(i,j):
    assert i!=j
    return 0 if INF in (i,j) else LOG[i^j]%3


def mask(s):
    v=0
    for term in s.replace(' ','').split('+'):
        exponent={'1':0,'t':1}.get(term)
        if exponent is None:
            assert re.fullmatch(r't\^[0-9]+',term)
            exponent=int(term[2:])
        v |= 1<<exponent
    return v


def minimal(t):
    """Minimal polynomial mask over F2 of a trace in the label field."""
    f=[1]
    seen=set()
    while t not in seen:
        seen.add(t)
        f=[x^MUL[t][y] for x,y in zip([0]+f,f+[0])]
        t=MUL[t][t]
    assert set(f)<={0,1}
    return sum(x<<i for i,x in enumerate(f))


def circle(n):
    if n==255:
        t=GAMMA[1]^INV[GAMMA[1]]
        row=list(GAMMA)
    else:
        assert n==257
        for t in range(1,256):
            row=[INF]
            for _ in range(257):
                x=row[-1]
                row.append(0 if x==INF else INF if x==t else INV[x^t])
            if row[-1]==INF and len(set(row))==n:
                break
        assert row.pop()==INF and len(set(row))==257
    tr=[0,t]
    for _ in range(n):
        tr.append(MUL[t][tr[-1]]^tr[-2])
    assert tr[n:n+2]==tr[:2]
    return row,tr
