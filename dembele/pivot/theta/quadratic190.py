"""D190. Quadratic line functions from the polarized module, modulo 673."""
import argparse
from hashlib import sha256
import numpy as np

from correlations188 import MUL
from pairing import gram
from trace187 import P, GAMMA, save_once
from y_lines import RESULTS, echelon, line_indices, rank_test, read_values

U,V = 132,203
M = np.array([list(row) for row in MUL],dtype=np.int64)
MASKS = np.arange(256,dtype=np.int64)
INV = np.argmax(M==1,axis=1)
SQUARE = M[MASKS,MASKS]
POW16 = SQUARE[SQUARE[SQUARE[SQUARE]]]
# Slopes in Hecke coordinates. Representatives aligned with y_lines.line_indices.
SLOPES = [0,256]+[int(POW16[c]) for c in GAMMA[:15]]
ROOT = RESULTS/"theta_d190"


def point(r,s):
    """Map Hecke coordinates (r,s) to packed script-12 labels."""
    t = POW16[s]
    return (r^t)+256*(M[U,r]^M[V,t])


def characters():
    """beta((x,y),(z,w))=ell(x*w+y*z). Check on the full binary basis."""
    beta = gram()
    ell = np.array([beta(int(point(1,0)),int(point(0,i))) for i in MASKS])
    basis = [(1<<j,0) for j in range(8)]+[(0,1<<j) for j in range(8)]
    for x,y in basis:
        for z,w in basis:
            assert beta(int(point(x,y)),int(point(z,w)))==ell[M[x,w]^M[y,z]]
    cols = np.array([sum(int(ell[M[c,1<<j]])<<j for j in range(8)) for c in MASKS])
    assert sorted(cols.tolist())==list(range(256))
    assert np.array_equal(ell[M],np.array([i.bit_count()%2 for i in range(256)])[cols[:,None]&MASKS])
    return cols


def grid(slope):
    # Choose det(e,f)=1, e on L. Enumerate the complement as (t/s)e+s*f.
    s = MASKS[1:,None]
    r = M[INV[s],MASKS]
    if slope==256:
        return point(s,r)
    return point(r,s^M[slope,r])


def walsh(z):
    """Unnormalized binary Fourier transform in the middle coordinate."""
    h = np.array(z,dtype=np.int64,copy=True,order="C")
    i = 1
    while i<256:
        view = h.reshape(h.shape[0],-1,2,i,h.shape[2])
        a,b = view[:,:,0],view[:,:,1]
        tmp = a-b
        a += b
        b[:] = tmp
        i *= 2
    return h%P


def action(a=156):
    """Galois sums over (a,b) -> (a^2,b^2). Keep all 256 choices of b."""
    b = MASKS
    for _ in range(8):
        yield M[a,MASKS[1:]]-1,M[a,b],M[INV[a],b]
        a,b = SQUARE[a],SQUARE[b]


def interpolation():
    nodes = np.arange(33,dtype=np.int64)
    v = np.ones((33,33),dtype=np.int64)
    for i in range(1,33):
        v[:,i] = v[:,i-1]*nodes%P
    reduction = np.eye(33,17,dtype=np.int64)
    for i in range(17,33):
        reduction[i] = (-131*reduction[i-17]-reduction[i-16])%P
    solve,pivots = echelon(np.hstack((v.T,reduction)),reduce=True)
    assert pivots==list(range(33))
    back = solve[:,33:]
    assert np.array_equal(v.T@back%P,reduction)
    return v[:,:17].T,back


def quadratic(values,labels,chars,transforms,a=156):
    basis,back = transforms
    W = walsh(values[labels])[:,chars,:]@basis%P
    out = np.zeros((256,33),dtype=np.int64)
    for rows,left,right in action(a):
        # Each sum has 8*255 terms of size at most 672^2.
        out += (W[:,left,:]*W[rows[:,None],right,:]).sum(axis=0)
    return (out%P)@back%P


def compute(values,a=156):
    chars = characters()
    transforms = interpolation()
    line = line_indices(U,V)
    h = []
    for j,slope in enumerate(SLOPES):
        labels = grid(slope)
        assert np.array_equal(np.sort(np.concatenate((labels.ravel(),line[j]))),np.arange(1,65536))
        h.append(quadratic(values,labels,chars,transforms,a))
    h = np.stack(h)
    assert not h[:2,:,1:].any()
    sums = values[line].sum(axis=1)%P
    obs = np.concatenate((sums[:,None],h),axis=1)
    pivots = rank_test(obs)
    print("Rank with 1, line sum and 256 quadratics",len(pivots),"unused",
          [j for j in range(258) if j not in pivots],flush=True)
    return obs,pivots


def main(save=False):
    _,values = read_values()
    obs,pivots = compute(values)
    traces = (obs[:2,:,0].sum(axis=0)+17*obs[2:,:,0].sum(axis=0)-16*obs[2:,:,16].sum(axis=0))%P
    assert int(traces[0])==401
    print("Distinct quadratic traces",len(set(traces[1:])),"fixed roots",obs[:2,0,0])
    report = dict(slopes=[U,V],a=156,rank=len(pivots),columns=pivots,
                  characters=characters().tolist(),traces=traces.tolist(),
                  feature_sha256=sha256(obs.astype("<u2").tobytes()).hexdigest())
    if save:
        ROOT.mkdir(exist_ok=True)
        save_once(ROOT/"rank.json",report)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--save",action="store_true")
    main(ap.parse_args().save)
