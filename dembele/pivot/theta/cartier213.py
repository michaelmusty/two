"""D213. Cartier on the cubic via two base traces and one formal branch."""
from hashlib import sha256
import json

from sage.all import GF, PolynomialRing, identity_matrix, matrix, vector
from prym209 import PIVOT, model
from trace187 import save_once

DEST = PIVOT/'results/theta_d213'
POINTS = {
    31: [[4,4,15,1,6,28,16,16,14,10,29,18,21,18,0,1],
         [27,16,5,21,5,6,5,1,18,25,26,15,27,3,3,1]],
    97: [[0,1,94,85,69,83,92,86,6,65,39,45,73,42,20,74],
         [1,96,79,54,5,23,34,40,36,33,31,53,60,73,93,66]],
}


def chart(quad, at):
    """Check the base locus and the length of the chosen fibre."""
    R = quad[0].parent()
    u,v = R.gens()[-2:]
    c = R.base_ring()(at[-2])/R.base_ring()(at[-1])
    assert R.ideal(quad+[u,v]).dimension() == 0
    I = R.ideal(quad+[u-c, v-1])
    assert I.dimension() == 0 and len(I.normal_basis()) == 30


def row(f, n):
    return f.truncate(n).padded_list(n)


def jets(r, p, pairs, rows, at):
    """x16=1, x15=x15(P)+s. An invertible minor gives all coordinates."""
    k = GF(p)
    A = matrix(k, rows)
    R = PolynomialRing(k,'s')
    at = vector(k,at)
    at /= at[-1]
    v = vector(k, [at[i]*at[j] for i,j in pairs])
    assert A*v == 0
    jac = A*matrix(k, [[(i==l)*at[j]+(j==l)*at[i] for l in range(15)] for i,j in pairs])
    iv = list(jac[:,:14].pivot_rows())
    assert len(iv) == 14
    J = jac.matrix_from_rows(iv)
    inv = J[:,:14].inverse()
    H = -inv*A.matrix_from_rows(iv)
    h = -inv*J.column(14)
    import numpy as np
    x = np.zeros((r,16),dtype='float64')
    x[0] = list(map(int,at))
    x[1,:15] = list(map(int,h))+[1]
    rev = x[::-1].copy()
    # Compute the degree-n quadratic terms from strictly lower positive
    # degrees. The coefficient of the unknown linear term is the same
    # Jacobian at every step. Verify every equation again over GF(p).
    assert (p-1)**3*r*136 < 2**53
    b = np.zeros((14,16,16), dtype='float64')
    for j,(u,w) in enumerate(pairs):
        b[:,u,w] = [int(c) for c in H.column(j)]
    b = b.reshape(14,256)
    for n in range(2,r):
        z = x[1:n].T @ rev[r-n:r-1]
        x[n,:14] = (b @ z.reshape(256)) % p
        rev[r-1-n] = x[n]
    a = [R(c) for c in x.T.astype('int64').tolist()]
    assert a[15] == 1 and a[14] == at[14]+R.gen()
    m = [(a[i]*a[j]).truncate(r) for i,j in pairs]
    assert all(sum(t*c for t,c in zip(m,line) if c).truncate(r) == 0 for line in A)
    return a


def eval_monomial(x, idx, n):
    if len(idx)==1:
        return x[idx[0]].truncate(n)
    return (eval_monomial(x,idx[:-1],n)*x[idx[-1]]).truncate(n)


def forms_on_branch(x,forms,n):
    def value(F):
        d = F.dict()
        return sum(c*eval_monomial(x,[i for i,e in enumerate(m) for _ in range(e)],n)
                   for m,c in d.items()).truncate(n)
    ell,A,H = map(value, forms)
    assert ell[0]
    return ell, A, (H*ell.inverse_series_trunc(n)).truncate(n)


def bases(x, length=193):
    """Choose independent sections by their Taylor coefficients."""
    k = x[0].base_ring()
    y = [f.truncate(length) for f in x]
    out = {1:[(i,) for i in range(16)]}
    for d in range(2,7):
        # Use the preceding degree times the pencil first.
        keys = [a+(i,) for i in [15,14]+list(range(14)) for a in out[d-1]]
        keys = list(dict.fromkeys(tuple(sorted(a)) for a in keys))
        size = 30*d-15
        for batch in [2*len(out[d-1]),len(keys)]:
            mat = matrix(k, [row(eval_monomial(y,a,length),length) for a in keys[:batch]])
            ids = mat.pivot_rows()
            if len(ids) == size:
                break
        assert len(ids)==size
        out[d] = [keys[i] for i in ids]
    return out


def wronskian(x,B,n,r=193):
    # W = ds / omega_16 in this affine chart. W and x_i' W are cubics.
    k = x[0].base_ring()
    C = [eval_monomial(x,a,r) for a in B]
    L = matrix(k,[row(c,r) for c in C])
    N = L.right_kernel_matrix().transpose()
    W = identity_matrix(k,len(C))
    for z in x[:14]:
        g = z.derivative().truncate(r)
        M = matrix(k,[row(c*g,r) for c in C])*N
        W = (W*M).left_kernel_matrix()*W
        if W.nrows() == 1:
            break
    assert W.nrows()==1
    sol = W.row(0)
    c = sum(eval_monomial(x,a,n)*v for a,v in zip(B,sol) if v)
    assert c[0]
    return c/c[0]


def power_trace(a,b,p,n):
    """In Z^3 = A Z + B get coefficients of Z,Z^2 in powers p and 2p."""
    k = a.base_ring()
    R = a.parent()
    A,B = -3*a/k(2), -b/k(2)
    def mul(v,w):
        c = [sum((v[i]*w[d-i]).truncate(n)
                 for i in range(max(0,d-2),min(2,d)+1)) for d in range(5)]
        return ((c[0]+B*c[3]).truncate(n), (c[1]+A*c[3]+B*c[4]).truncate(n),
                (c[2]+A*c[4]).truncate(n))
    v = (R.zero(),R.one(),R.zero())
    u = (R.one(),R.zero(),R.zero())
    while p:
        if p&1:
            u = mul(u,v)
        p //= 2
        if p:
            v = mul(v,v)
    w = mul(u,u)
    return [[u[1],u[2]],[w[1],w[2]]]


def operator(x,forms,p,m=193,details=False):
    # rows ordered by v (degree 4), then u (degree 6)
    n = p*m
    assert m > 180
    k = GF(p)
    R = x[0].parent()
    B = bases(x)
    if details: print('basis',flush=True)
    W = wronskian(x,B[3],n)
    ell,a,b = forms_on_branch(x,forms,n)
    assert 2*a[0]**3+b[0]**2
    D = (ell*W).truncate(n)
    I = D.inverse_series_trunc(n)
    if details: print('forms',flush=True)
    Z = power_trace(a,b,p,n)
    T = [[(e*I).truncate(n) for e in v] for v in Z]
    L = [[eval_monomial(x,c,n) for c in B[d]] for d in [4,6]]
    ans = []
    for i in range(2):
        src = matrix(k,[row(t,m) for t in L[i]])
        w = []
        for j in range(2):
            for t in L[j]:
                h = t*T[i][j]
                z = R([h[d*p-1] for d in range(1,m+1)])
                w.append(row(z*D.truncate(m),m))
        dst = matrix(k,w)
        u = src.solve_left(dst)
        assert u*src == dst
        ans.append(u)
    C = ans[0].augment(ans[1])
    V = matrix(k,[row(z,m) for z in x])
    e = W.inverse_series_trunc(n)
    y = []
    for z in x:
        h = z*e
        y.append(row(R([h[d*p-1] for d in range(1,m+1)])*W.truncate(m),m))
    C0 = V.solve_left(matrix(k,y))
    assert C0*V == matrix(k,y)
    return C,C0,B


def compute(p,pt,m=193,details=False):
    _,quad,forms,_,pairs,rows,_=model(GF(p))
    chart(quad, pt)
    x=jets(m*p,p,pairs,rows,pt)
    if details: print('jets',flush=True)
    return operator(x, forms, p, m, details)


def digits(v):
    return list(map(int,v))


def rows_of(A):
    return [digits(v) for v in A.rows()]


def small_order(g):
    """Return the first exponent up to the residue bound, or zero."""
    t = g.parent().one()
    x = g.parent().gen()
    for j in range(1,1351):
        t = t*x % g
        if t == 1:
            return j
    return 0


def regular(C):
    f = C.charpoly()
    h = f.parent().one()
    for g,e in f.factor():
        if g[0] and not small_order(g):
            h *= g**e
    assert h.degree() == 48 and h.is_squarefree() and h[0]
    assert h.gcd(f//h) == 1
    M = h(C).left_kernel_matrix().echelon_form()
    assert M.dimensions() == (48,270)
    H = M.solve_left(M*C)
    assert H*M == M*C and H.charpoly() == h
    return M,H


def report(C,C0,B):
    k = C.base_ring()
    p = int(k.order())
    M,H = regular(C)
    assert C.dimensions() == (270,270) and C0.dimensions() == (16,16)
    assert C0.trace() == {31:13,97:8}[p] and H.trace() == {31:-18,97:-50}[p]
    f,h = C.charpoly(),H.charpoly()
    degrees = sorted(int(g.degree()) for g,e in h.factor() for _ in range(e))
    assert degrees == {31:[16,32],97:[6]*8}[p]
    files = [PIVOT/'exact_lists.m',PIVOT/'results/canonical_cubic_exact.m',
             PIVOT/'results/cubic_contents.m']
    return dict(p=p, input_sha256={a.name:sha256(a.read_bytes()).hexdigest() for a in files},
                basis={str(d):[list(v) for v in B[d]] for d in [4,6]},
                ambient_sha256=sha256(bytes(digits(C.list()))).hexdigest(),
                ambient_charpoly=digits(f), old=rows_of(C0), regular=rows_of(M),
                cartier=rows_of(H), h=digits(h), degrees=degrees)


def read_certificate(p):
    return json.loads((DEST/f'cartier{p}.json').read_bytes())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    for p in POINTS:
        result = report(*compute(p,POINTS[p][0]))
        save_once(DEST/f'cartier{p}.json',result)
        print(p,result['degrees'],result['ambient_sha256'],flush=True)
