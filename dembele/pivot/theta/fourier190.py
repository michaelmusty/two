"""D190. All global quadratic traces at the full D187 precision via one Walsh transform."""
from hashlib import sha256
import json
from time import monotonic

import numpy as np
from sage.all import ZZ, matrix, identity_matrix

from chatelet187 import expected_data
from correlations188 import SOURCE, OUT, trace_row
from quadratic190 import ROOT, M, MASKS, SQUARE, point, characters
from trace187 import FROB, N, P, frobenius, read_values, save_once
from verify188 import checked, groups


def walsh_vector(z):
    """In place, without normalization. Work on one power-basis coordinate."""
    i = 1
    while i<len(z):
        view = z.reshape(-1,2,i)
        a,b = view[:,0],view[:,1]
        tmp = a-b
        a += b
        b[:] = tmp
        i *= 2


def maps(values):
    # Map raw orbit records to the same symplectic coordinates as the line grid.
    forward = point(MASKS,MASKS[:,None]).ravel()
    inverse = np.argsort(forward)
    assert np.array_equal(forward[inverse],np.arange(65536))
    a,b = np.array(list(values)).T
    t = np.array(FROB)
    labels = inverse[M[a[:,None],t]+256*M[b[:,None],t]]
    assert np.array_equal(np.sort(labels.ravel()),np.arange(1,65536))
    # The character on a test vector (r,s) is ell(c*(x*s+y*r)).
    chars = characters()
    x,y = labels[:,0]%256,labels[:,0]//256
    indices = chars[M[MASKS[:,None],y]]+256*chars[M[MASKS[:,None],x]]
    return labels.ravel(),indices


def transforms(values,n):
    """Return sum over y,z != 0 of (-1)^beta(c*z,y) U_y U_z for every c."""
    m = P**n
    labels,indices = maps(values)
    f = frobenius(n)
    I = identity_matrix(ZZ,17)
    A = matrix(ZZ,[f([int(v) for v in row]) for row in I.rows()])
    powers = [I]
    for _ in range(16):
        powers.append(powers[-1]*A%m)
    assert powers[-1]*A%m==I
    data = matrix(ZZ,[[z%m for z in row] for row in values.values()])
    forms = matrix(ZZ,[trace_row(row) for row in data.rows()])%m
    out = [ZZ(0)]*256
    # sigma^k is linear. One product supplies one coordinate at all 17 conjugates.
    for j in range(17):
        T = matrix(ZZ,[R.column(j) for R in powers]).transpose()
        z = np.empty(65536,dtype=object)
        z[0] = ZZ(0)
        z[labels] = (data*T%m).list()
        walsh_vector(z)
        # Trace U_y times its Fourier partner on each of the 3855 orbits.
        col = np.array(list(forms.column(j)),dtype=object)
        for c,v in enumerate(indices):
            out[c] += (col*z[v]).sum()
        if j in (0,7,16):
            print("Transformed",j+1,"of 17 coordinates",flush=True)
    return [int(z%m) for z in out]


def resulting_traces(f,n):
    m = P**n
    data = json.loads((SOURCE/"moments.json").read_text())
    s1 = data["point_sums"][0]
    assert f[0]==s1*s1%m
    l2 = next(z for u,v,z,_ in data["lines"] if (u,v)==(132,203))
    cs = json.loads((OUT/"offsets.json").read_text())["values"]
    # For z=a*y, every line except the line of y contributes. For an
    # independent pair, exactly the line of z+a*y contributes.
    correction = 256*sum(cs[2**k] for k in range(8))-8*l2
    z = np.arange(256)
    raw = []
    for _ in range(8):
        raw.append([f[c] for c in z])
        z = SQUARE[z]
    traces = [(sum(col)+correction)%m for col in zip(*raw)]
    rank = json.loads((ROOT/"rank.json").read_text())
    assert [v%P for v in traces]==rank["traces"][1:]
    assert len(set(traces))<=36
    return traces


def main():
    started = monotonic()
    path = SOURCE/"values.jsonl.gz"
    values = read_values(path,expected_data())
    raw = transforms(values,N)
    traces = resulting_traces(raw,N)
    D = json.loads((OUT/"recognition.json").read_text())["D"]
    distinct = sorted(set(traces))
    matches = [checked(z,D**2) for z in distinct]
    hits = [h for h in matches if h]
    print("Distinct sums",len(distinct),"matches",len(hits),"elapsed",round(monotonic()-started,2))
    if hits:
        print("Largest primitive height",max(h["bits"] for h in hits),"largest scaled bits",
              max((abs(x)*(D**2//h["denominator"])).bit_length() for h in hits for x in h["numerator"]))
    report = dict(sha256=sha256(path.read_bytes()).hexdigest(),precision=N,scale=D,
                  fourier=raw,traces=traces,recognition=[dict(residue=z,match=h)
                                                       for z,h in zip(distinct,matches)])
    save_once(ROOT/"traces.json",report)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
