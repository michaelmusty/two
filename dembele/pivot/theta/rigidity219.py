"""D219. Infinitesimal constraints from the D213 and D215 operators."""
from hashlib import sha256
import json
from sage.all import GF, matrix
from cartier213 import (POINTS, DEST as CARTIER, eval_monomial, forms_on_branch,
                        jets, model, read_certificate, row)
from trace187 import save_once

DEST = CARTIER.parent / 'theta_d219'
POINT_Z = {31: 29, 97: 78}
PAIRS = [(i, j) for j in range(1, 48) for i in range(j)]


def inputs(p, point, n):
    k = GF(p)
    data = read_certificate(p)
    digest, _, forms, _, pairs, rows, _ = model(k)
    assert all(digest[key] == value for key, value in data['input_sha256'].items())
    x = jets(n, p, pairs, rows, POINTS[p][point])
    M, H = (matrix(k, data[key]) for key in ('regular', 'cartier'))
    assert M.dimensions() == (48, 270) and H.dimensions() == (48, 48)
    operators = {'cartier': H}
    if p == 31:
        target = json.loads((CARTIER.parent / 'theta_d215' / 'target.json').read_bytes())
        A = matrix(k, target['a'])
        assert k['X'](target['a_in_H'])(H) == A
        operators['sextic'] = A
    return data['basis'], x, forms, M, operators


def branch(p):
    # The common invertible differential factor cancels in every product.
    n = 253
    B, x, forms, M, ops = inputs(p, 1, n)
    ell, a, b = forms_on_branch(x, forms, n)
    R = x[0].parent()
    z = R(POINT_Z[p])
    m = 1
    while m < n:
        m = min(n, 2*m)
        d = (6*z*z + 3*a).inverse_series_trunc(m)
        z = (z - d*(2*z**3 + 3*a*z + b)).truncate(m)
    assert z[0] == POINT_Z[p] and (2*z**3 + 3*a*z + b).truncate(n) == 0
    assert ell[0]*(6*z[0]**2 + 3*a[0])
    L = matrix(GF(p), [row(f*eval_monomial(x, key, n), n)
                       for degree, f in [('4', z), ('6', 1)] for key in B[degree]])
    D = M*L
    assert D.rank() == 48
    return D, ops


def constraints(D, op):
    R = D.base_ring()['s']
    w, v = [[R(list(c)) for c in L.rows()] for L in (D, op*D)]
    return matrix(D.base_ring(), [row(w[i]*v[j] - w[j]*v[i], D.ncols())
                                  for i, j in PAIRS])


def report(p):
    D, ops = branch(p)
    out = {}
    for label, op in ops.items():
        Z = constraints(D, op)
        rows = list(map(int, Z.pivot_rows()))
        cols = list(map(int, Z.pivots()))
        assert len(rows) == len(cols) == 189
        det = int(Z.matrix_from_rows_and_columns(rows, cols).det())
        assert det != 0
        out[label] = dict(rank=len(rows), rows=rows, columns=cols, det=det,
                          sha256=sha256(bytes(map(int, Z.list()))).hexdigest())
    return out


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    DEST.mkdir(exist_ok=True)
    for p in POINT_Z:
        result = report(p)
        save_once(DEST / f'rank{p}.json', result)
        for name, v in result.items():
            print(p, name, 'rank', v['rank'], 'minor', v['det'], flush=True)
