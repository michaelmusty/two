"""D209. Point counts from the exact cubic, and the possible Hecke traces."""
import ast
from collections import Counter
from hashlib import sha256
import json
import re

from sage.all import (GF, PolynomialRing, PowerSeriesRing, ZZ, identity_matrix,
                      matrix, vector)
from branch207 import DATA, PIVOT
from trace187 import save_once

DEST = PIVOT/'results/theta_d209'
k = GF(31)


def read(s, name):
    txt = re.search(r'(?m)^'+name+r'\s*:=\s*([^;]+);', s)[1]
    return ast.literal_eval(txt)


def model(k=k):
    R = PolynomialRing(k, 16, 'x')
    X = R.gens()
    files = [PIVOT/'exact_lists.m', PIVOT/'results/canonical_cubic_exact.m',
             PIVOT/'results/cubic_contents.m', DATA/'cm_frame_cubic_point_counts.json',
             DATA/'levelraise_p2k_charpolys.m']
    texts = [file.read_text() for file in files]
    s, cub, scale, pts, levels = texts
    digest = {f.name: sha256(t.encode()).hexdigest() for f, t in zip(files, texts)}
    pairs = [(i-1, j-1) for i, j in read(s, 'pairs')]
    rows = read(s, 'rows')
    assert len(pairs) == 136 and len(rows) == 91
    mon = [X[i]*X[j] for i, j in pairs]
    quad = [sum(c*t for c, t in zip(row, mon)) for row in rows]
    ell = sum(b*x for b, x in zip(read(s, 'B3_linear_rows')[0], X))
    forms = []
    for name, deg in [('A', 4), ('P', 7)]:
        exps = read(cub, 'cx_exps'+str(deg))
        c = read(cub, 'cx_'+name)
        assert len(exps) == len(c) == len(set(map(tuple, exps)))
        assert all(sum(e) == deg for e in exps)
        denom = k(read(scale, 'ci_N'+name))
        forms.append(R({tuple(e): k(a)/denom for a, e in zip(c, exps)}))
    # Read only base-point coordinates, never fibre data or expected counts.
    data = json.loads(pts)
    assert data['field_modulus'] == [3, 29, 1]
    points = [r['base_points'] for r in data['point_counts']]
    return digest, quad, (ell, *forms), points, pairs, rows, levels


def normalized(p):
    h = next(a for a in p if a)
    return tuple(a/h for a in p)


def pencil(quad):
    """Enumerate the fibres of (X15:X16) over a prime field."""
    R = quad[0].parent()
    X, k = R.gens(), R.base_ring()
    assert k.is_prime_field()
    for l in [*range(int(k.order())), None]:
        w = [X[-1]-1, X[-2]-l] if l is not None else [X[-1], X[-2]-1]
        I = R.ideal(quad+w)
        J = R.ideal(I.groebner_basis())
        B = I.normal_basis()
        assert len(B) == 30
        one = vector(k, [int(x == 1) for x in B])
        for j in range(10):
            a = sum(((i+17)**(j+2)+j*i+1)*x for i, x in enumerate(X))
            mult = matrix(k, [[b.monomial_coefficient(r) for r in B]
                              for b in (J.reduce(a*s) for s in B)])
            powers = []
            v = one
            for _ in range(30):
                powers.append(v)
                v = v*mult
            basis = matrix(k, powers)
            if basis.is_invertible():
                break
        else:
            raise ValueError('No primitive element in fibre {}'.format(l))
        coord = matrix(k, [[b.monomial_coefficient(d) for d in B]
                           for b in (J.reduce(x) for x in X)])*basis.inverse()
        for t in mult.charpoly().roots(multiplicities=False):
            p = coord*vector(k, [t**i for i in range(30)])
            assert all(q(*p) == 0 for q in quad+w)
            yield normalized(p)


def local(p, quad, forms):
    """A local parameter and the leading discriminant at an exceptional point."""
    R = quad[0].parent()
    X, k = R.gens(), R.base_ring()
    ell, f4, f7 = forms
    # Keep the scale of the given representative to identify the series.
    idx = next(i for i, v in enumerate(p) if v)
    J = matrix(k, [[q.derivative(x)(*p) for x in X] for q in quad])
    U = identity_matrix(k, 16)
    [h] = J.stack(U.matrix_from_rows([idx])).right_kernel().basis()
    b = next(i for i in range(16) if h[i])
    Q = J.stack(U.matrix_from_rows([idx, b]))
    piv = Q.pivot_rows()
    mat = Q.matrix_from_rows(piv).inverse()
    S = PowerSeriesRing(k, 's', default_prec=5)
    z = S.gen()
    w = [v+t*z for v, t in zip(p, h/h[b])]
    for j in range(2, 5):
        v = mat*vector(k, [-quad[i](*w)[j] if i < len(quad) else 0 for i in piv])
        w = [a+c*z**j for a, c in zip(w, v)]
    w = [a.add_bigoh(5) for a in w]
    assert all(q(*w) == 0 for q in quad)
    assert ell(*w).valuation() <= 1
    a, b = f4(*w), f7(*w)/ell(*w)
    assert b.valuation() >= 0
    # At three of the F97 points Z=sW gives an etale cubic in W.
    if a.valuation() >= 2 and b.valuation() >= 3:
        assert k.order() == 97
        a, b = a/z**2, b/z**3
        assert 2*a[0]**3+b[0]**2
    d = -k(108)*(2*a**3+b**2)
    j = int(d.valuation())
    assert j <= 2 and d[j] != 0
    if j == 0:
        n = sum(2*x**3+3*a[0]*x+b[0] == 0 for x in k)
    else:
        assert a[0] != 0   # one simple root and one double root
        n = 2 if j % 2 else (3 if d[j].is_square() else 1)
    return [int(a[0]), int(b[0]), j, int(d[j]), n]


def prime_count(pts, quad, forms):
    ell, f4, f7 = forms
    hist, records = Counter(), []
    assert len(pts) == len({normalized(p) for p in pts}) == 50
    for i, p in enumerate(pts):
        assert all(q(*p) == 0 for q in quad)
        e, a, b = ell(*p), f4(*p), f7(*p)
        if not e or not 2*a**3*e**2+b**2:
            row = local(p, quad, forms)
            n = row[-1]
            records.append([i]+row)
        else:
            n = sum(2*x**3+3*a*x+b/e == 0 for x in k)
        hist[n] += 1
    assert hist == {0: 9, 1: 27, 2: 1, 3: 13}
    total = sum(i*n for i, n in hist.items())
    assert total == 68
    return dict(base=len(pts), fibres=[hist[i] for i in range(4)],
                exceptions=records, cover=total, trace=len(pts)-total)


def quadratic_bound(encoded, pairs, rows, forms):
    """A lower bound suffices. Only use smooth fibres of the affine cubic."""
    var = PolynomialRing(k, 'z').gen()
    L = GF(31**2, 'u', modulus=var**2+29*var+3)
    dec = [L(i % 31)+L.gen()*(i//31) for i in range(961)]
    pts = [[dec[b] for b in p] for p in encoded]
    assert len(pts) == len({normalized(p) for p in pts}) == 1400
    prods = matrix(L, [[p[i]*p[j] for i, j in pairs] for p in pts])
    assert not (prods*matrix(L, rows).transpose())
    z = PolynomialRing(L, 'z').gen()
    ell, f4, f7 = forms
    hist = Counter()
    for p in pts:
        e = ell(*p)
        if not e:
            continue
        a, b = f4(*p), f7(*p)/e
        if not 2*a**3+b**2:
            continue
        h = 2*z**3+3*a*z+b
        hist[int(h.gcd(pow(z, 961, h)-z).degree())] += 1
    total = sum(i*n for i, n in hist.items())
    upper = 31**2+1+2*16*31
    assert total == 2798 > upper
    return dict(fibres=[hist[i] for i in range(4)], base_upper=upper, cover_lower=total)


def traces(levels):
    Z = PolynomialRing(ZZ, 'z')
    z = Z.gen()
    candidates = []
    for k0 in range(3):
        s = levels.splitlines()[2+k0].strip().rstrip(',')
        assert re.fullmatch(r'[0-9 z*^+\-]+', s)
        f = Z(s)
        if k0 == 0:
            f, rem = f.quo_rem(z-32)
            assert not rem
        assert f.degree() == [57, 40, 48][k0]
        for g, _ in f.factor():
            d = int(g.degree())
            if 48 % d == 0:
                candidates.append([k0, d, -int(g[d-1])*(48//d)])
    assert [row for row in candidates if row[2] == -18] == [[2, 48, -18]]
    return candidates


def report(enumerate_base=False):
    digest, quad, forms, points, pairs, rows, levels = model()
    pts = [tuple(k(a) for a in p) for p in points[0]]
    if enumerate_base:
        assert set(pencil(quad)) == {normalized(p) for p in pts}
    return dict(sha256=digest, prime=prime_count(pts, quad, forms),
                quadratic=quadratic_bound(points[1], pairs, rows, forms), traces=traces(levels))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report(enumerate_base=True)
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'counts.json', obj)
    print(obj['prime'], obj['quadratic'], obj['traces'])
