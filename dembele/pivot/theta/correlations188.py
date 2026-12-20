"""D188. Quadratic correlations from D187's representatives. Offline Python 3."""
from hashlib import sha256
from itertools import combinations
import json

from chatelet187 import RESULTS, expected_data
from pairing import isotropic
from trace187 import GAMMA, N, expand, label_product, read_values, save_once
from worker187 import MOD

SOURCE = RESULTS / "theta_d187"
OUT = RESULTS / "theta_d188"
# Multiplication in the field of masks, in script 12 coordinates.
MUL = [bytes(label_product(a,b) for b in range(256)) for a in range(256)]


def transform(u,v,j):
    """The two columns of P diag(gamma^j,gamma^(16j)) P^-1 acting on masks.

    P has columns (1,u) and (1,v). Only finite slopes occur in D186.
    """
    assert 0<=u<v<256
    c,d = GAMMA[j%255],GAMMA[16*j%255]
    inv = MUL[u^v].index(1)
    def column(x,y):
        a,b = MUL[c][MUL[inv][x]],MUL[d][MUL[inv][y]]
        r,s = a^b,MUL[u][a]^MUL[v][b]
        return [x+256*y for x,y in zip(MUL[r],MUL[s])]
    left,right = column(v,u),column(1,1)
    assert left[1]^right[u]==c+256*MUL[u][c]
    assert left[1]^right[v]==d+256*MUL[v][d]
    return left,right


def trace_row(z):
    """Coefficients of w -> trace(z*w), using powers 0 through 32."""
    # Only exponents 0,16,17,32 have nonzero power sum.
    return [17*z[0]-16*z[16]]+[
        -16*z[16-k]-17*131*z[17-k]+(16*z[16] if k==16 else 0)
        for k in range(1,17)]


def correlation(rows,table,width,u,v,offsets):
    """Sum over all T and supplied offsets. The scalar commutes with Frobenius."""
    assert 0<len(offsets)<=255
    maps = [transform(u,v,j) for j in offsets]
    total = 0
    for a,b,form in rows:
        # From D187, packed sums of at most 255 terms are carry-free.
        w = sum(table[left[a]^right[b]] for left,right in maps)
        buf = w.to_bytes(width*17,"little")
        total += sum(x*int.from_bytes(buf[i:i+width],"little")
                     for x,i in zip(form,range(0,len(buf),width)))
    return total%MOD


def compute(pair):
    path = SOURCE/"values.jsonl.gz"
    moments = json.loads((SOURCE/"moments.json").read_text())
    digest = sha256(path.read_bytes()).hexdigest()
    assert digest==moments["sha256"] and moments["precision"]==N
    pairs = list(combinations(isotropic(),2))
    assert pairs==[(u,v) for u,v,_,_ in moments["lines"]] and pair in pairs
    values = read_values(path,expected_data())
    rows = [(a,b,trace_row(z)) for (a,b),z in values.items()]
    print("Expanding the 3855 Frobenius orbits.",flush=True)
    table,width = expand(values,N)
    OUT.mkdir(exist_ok=True)
    u,v = pair
    # C_j=C_{-j} by exchanging the two factors. Test a nonzero case directly.
    small = [correlation(rows,table,width,u,v,[j]) for j in range(128)]
    assert small[1]==correlation(rows,table,width,u,v,[-1])
    all_c = small+small[:0:-1]
    assert all_c[0]==moments["point_sums"][1]
    assert sum(all_c)%MOD==next(a for i,k,a,_ in moments["lines"] if (i,k)==pair)
    save_once(OUT/"offsets.json",dict(sha256=digest,slopes=list(pair),values=all_c))
    print("Recovered both square sums from offsets.",flush=True)
    # The order-17 offsets {15*2^i : 0 <= i < 8} contain four inverse pairs.
    offsets = [15,30,60,120]
    test = []
    for a,b in pairs:
        z = 2*correlation(rows,table,width,a,b,offsets)%MOD
        if (a,b)==pair:
            assert z==sum(all_c[j] for j in offsets+[-j for j in offsets])%MOD
        test.append([a,b,z])
    save_once(OUT/"order17.json",dict(sha256=digest,offsets=offsets,lines=test))
    print("Checked the order-17 orbit on all 136 pairs.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    compute((132,203))
