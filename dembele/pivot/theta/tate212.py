"""D212. Recover the two axes from the geometric Tate pairing alone."""
from ast import literal_eval
from hashlib import sha256

from sage.all import GF, Integers, PolynomialRing, matrix
from pairing import gram, mul, powers, times
from run212 import DEST, checksums, source
from switch205 import R, Z, input_polynomial
from trace187 import save_once

G = Z**8+Z**7+Z**6+Z**4+Z**2+Z+1


def logs(norm):
    path = DEST/('norm.log' if norm else 'tate.log')
    rows = path.read_text().splitlines()
    assert rows[0] == 'INPUT '+sha256(source(norm)).hexdigest()
    assert rows[-1] == 'DONE|212'
    assert len(checksums()) == 5
    assert all(key+': OK' in rows for key in checksums())
    if norm:
        for i in [0, 15]:
            assert rows.count('NORM|'+str(i)+'|square verified') == 1
        for n, rank in [(65, 50), (66, 51), (131, 116)]:
            assert f'S51|{n}P rank {rank}, expected {rank}' in rows
    return rows


def read(rows):
    signs = {}
    for line in rows:
        if line.startswith('D212|'):
            _, a, b, w, v = line.split('|')
            assert a in ('0', '15') and b in ('0', '15')
            key = int(a)//15, int(b)//15
            assert key not in signs
            signs[key] = [literal_eval(w), literal_eval(v)]
            for z in signs[key]:
                assert len(z) == 17 and set(z) == {0, 1}
    assert len(signs) == 4
    W, T = [matrix(GF(2), 16, 16, lambda i, j: signs[i//8, j//8][s][(j%8-i%8)%17])
            for s in range(2)]
    old = gram()
    assert W.is_invertible() and T.is_invertible()
    assert T.is_symmetric() and not any(T.diagonal())
    for i in range(16):
        for j in range(16):
            assert W[i,j] == old(1 << i, 1 << j)
    # Check all shifts, including the redundant measurements.
    orbit = powers(2, 17)
    def vec(x):
        return matrix(GF(2), 1, 16, [(x >> t) & 1 for t in range(16)])
    for (i,j), (w,v) in signs.items():
        a, b = 1 << (8*i), 1 << (8*j)
        for h, m in enumerate(orbit):
            assert w[h] == old(a, times(m,b))
            assert v[h] == int((vec(a)*T*vec(times(m,b)).transpose())[0,0])
    return W, T


def mask(v):
    return sum(2**i*int(c) for i,c in enumerate(v))


def geometry(rows):
    W, T = read(rows)
    M = W.inverse()*T
    c = [mask(M.column(j)) for j in [0, 8]]
    for i in range(16):
        assert mask(M.column(i)) == times(1 << (i%8), c[i//8])
    a,b = [v & 255 for v in c]
    d,e = [v >> 8 for v in c]
    lines = []
    for s in range(256):
        y = a ^ mul(b,s)
        if d ^ mul(e,s) == mul(s,y):
            lines.append([s, y])
    if not b:
        lines.append([256,e])
    assert len(lines) == 2 and lines[0][1] != lines[1][1]
    return dict(matrix=[[a,b],[d,e]], lines=lines, weil_rank=int(W.rank()),
                tate_rank=int(T.rank()), binary_charpoly=list(map(int, M.charpoly())))


def prediction():
    h,digest = input_polynomial(673)
    P = sum(c*Z**(48-i)*(Z**2+673)**i for i,c in enumerate(h))
    f = P.change_ring(GF(2))
    g = G.change_ring(GF(2))
    x = g.parent().gen()
    assert g.is_irreducible() and f.valuation(g) == 2
    assert f.gcd(x**17-1) == (x+1)*g

    # Compute P(w+2wU)/4 modulo two. Work modulo eight before division.
    A = R.change_ring(Integers(8))
    B = A.quotient(A(G),'r')
    w = B.gen()**256
    assert w**17 == 1
    k = GF(256, 't', modulus=g)
    t = k.gen()
    def div4(v):
        z = [int(c) for c in v.lift()]
        assert all(c in (0,4) for c in z)
        return k([c//4 for c in z])
    def enc(v):
        return mask(v.polynomial().list())
    L = PolynomialRing(k, 'U')
    q = L([div4(P(w)), div4(2*w*P.derivative()(w)),
           div4(2*w**2*P.derivative(2)(w))])
    assert q.degree() == 2 and q.is_squarefree()
    roots = q.roots(multiplicities=False)
    assert len(roots) == 2 and roots[0]**16 == roots[1]
    assert enc(t) == 2
    return dict(hecke_sha256=digest, taylor=list(map(enc,q.list())),
                eigenvalues=sorted(map(enc,roots)))


def report():
    logs(True)
    geom = geometry(logs(False))
    pred = prediction()
    assert sorted(y for _,y in geom['lines']) == pred['eigenvalues']
    return dict(geometry=geom, prediction=pred,
                logs={name: sha256((DEST/name).read_bytes()).hexdigest()
                      for name in ['norm.log', 'tate.log']})


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report()
    save_once(DEST/'pairing.json', obj)
    print(obj)
