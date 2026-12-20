"""D190. Assemble the quadratic basis over Z/673^n and check the matrix pair.

Sage's Python. Only one of the 33 interpolation nodes is expanded at a time.
"""
import argparse
from hashlib import sha256
import json
from math import prod
from time import monotonic

import numpy as np
from sage.all import ZZ, matrix, identity_matrix, vector

from chatelet187 import expected_data
from correlations188 import OUT, SOURCE
from quadratic190 import ROOT, U, V, M, SLOPES, characters, action, grid
from trace187 import P, N, FROB, frobenius, read_values, save_once
from trace_basis189 import traces, recover, digest
from y_lines import line_indices


def interpolation(m):
    nodes = range(-16,17)
    rows = []
    for j in nodes:
        a = [1]
        for i in nodes:
            if i!=j:
                a = [u-i*v for u,v in zip([0]+a,a+[0])]
        for k in range(32,16,-1):
            a[k-16] -= a[k]
            a[k-17] -= 131*a[k]
        mult = pow(prod(j-i for i in nodes if i!=j),-1,m)
        rows.append([x*mult%m for x in a[:17]])
    T = matrix(ZZ,rows).transpose()
    Z = matrix(ZZ,[[j**i for i in range(17)] for j in nodes])
    assert T*Z%m==identity_matrix(ZZ,17)
    return Z,T


def evaluated(values,n,nodes):
    """Apply the node evaluation AFTER each Frobenius substitution by linearity."""
    m = P**n
    f = frobenius(n)
    I = identity_matrix(ZZ,17)
    F = matrix(ZZ,[f(list(map(int,row))) for row in I.rows()])
    powers = [I]
    for j in range(16):
        powers.append(powers[-1]*F%m)
    assert powers[-1]*F%m==I
    a,b = np.array(list(values)).T
    t = np.array(FROB)
    labels = (M[a[:,None],t]+256*M[b[:,None],t]).ravel()
    assert np.array_equal(np.sort(labels),np.arange(1,65536))
    data = matrix(ZZ,[[x%m for x in z] for z in values.values()])
    for v in nodes.rows():
        projection = matrix(ZZ,[A*v%m for A in powers]).transpose()
        raw = np.empty(65536,dtype=np.int64 if n<=2 else object)
        raw[0] = 0
        raw[labels] = (data*projection%m).list()
        yield raw


def walsh(x):
    # The columns are indexed by the 256 elements of the binary field.
    # On the small path the butterfly results have size at most 256*(m-1).
    for i in (1,2,4,8,16,32,64,128):
        y = x.reshape(255,-1,2,i)
        a,b = y[:,:,0],y[:,:,1]
        tmp = a-b
        a += b
        b[:] = tmp


def node_sums(x,transforms,m):
    walsh(x)
    if x.dtype==np.int64:
        # m<=673^2, so 8*255*(m-1)^2 fits in a signed 64-bit integer.
        assert 8*255*(m-1)**2<2**63
        x %= m
    result = np.zeros(256,dtype=x.dtype)
    for left,right in transforms:
        result += (x.ravel()[left]*x.ravel()[right]).sum(axis=0)
    return (result%m).tolist()


def features(values,n):
    m = P**n
    chars = characters()
    rows = np.arange(255)[:,None]
    maps = [(256*rows+chars[left],256*target[:,None]+chars[right])
            for target,left,right in action()]
    direct = line_indices(U,V)
    grids = [grid(slope) for slope in SLOPES]
    W,T = interpolation(m)
    sampled = [[] for _ in SLOPES]
    start = monotonic()
    for k,raw in enumerate(evaluated(values,n,W),1):
        for j,labels in enumerate(grids):
            h = node_sums(raw[labels],maps,m)
            sampled[j].append([int(raw[direct[j]].sum()%m)]+h)
        if k in (1,8,16,24,33):
            print("Nodes",k,"of 33 in",round(monotonic()-start,2),"seconds",flush=True)
    return [T*matrix(ZZ,z)%m for z in sampled]


def run(n):
    m = P**n
    path = SOURCE/"values.jsonl.gz"
    values = read_values(path,expected_data())
    start = monotonic()
    obs = features(values,n)
    rank = json.loads((ROOT/"rank.json").read_text())
    assert rank["columns"]==list(range(257)) and rank["a"]==156
    small = np.array([[(x%P).list() for x in A.columns()] for A in obs],dtype="<u2")
    assert sha256(small.tobytes()).hexdigest()==rank["feature_sha256"]
    assert all(not A[1:] for A in obs[:2])
    # Compare all 256 sums, including the spare column, against a different
    # computation that does not enumerate lines.
    ref = json.loads((ROOT/"traces.json").read_text())
    assert ref["sha256"]==sha256(path.read_bytes()).hexdigest()
    sums = obs[0][0]+obs[1][0]+sum(17*A[0]-16*A[16] for A in obs[2:])
    assert list(sums[1:]%m)==[z%m for z in ref["traces"]]
    one = matrix(ZZ,17,1,[1]+[0]*16)
    blocks = [one.augment(A[:,:256]) for A in obs]
    B,C = traces(blocks,m)
    assert list(B[0][1:])==list(sums[:256]%m)
    print("Constructed both matrices in",round(monotonic()-start,2),"seconds",flush=True)
    coeff = recover(B,C,n)
    expected = json.loads((OUT/"local257.json").read_text())
    assert expected["sha256"]==ref["sha256"] and expected["slopes"]==[U,V]
    assert coeff==[z%m for z in expected["coefficients"]]
    print("All traces and coefficients match modulo 673^"+str(n),"in",round(monotonic()-start,2),"seconds")
    return dict(sha256=ref["sha256"],precision=n,slopes=[U,V],a=156,
                upper_triangle_sha256=[digest(A,m) for A in (B,C)],
                coefficients_sha256=sha256(json.dumps(coeff,separators=(",",":")).encode()).hexdigest())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("n",type=int,choices=range(1,N+1),metavar="N")
    ap.add_argument("--save",action="store_true")
    args = ap.parse_args()
    result = run(args.n)
    if args.save:
        save_once(ROOT/f"matrices_{args.n}.json",result)
