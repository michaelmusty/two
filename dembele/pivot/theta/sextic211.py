"""D211. Exact octics over the common sextic of the two Hecke polynomials."""
import json
import sys

from sage.all import GF, NumberField, PolynomialRing, QQ, ZZ, matrix, pari, vector
from switch205 import DEST as OLD, R, Z, input_polynomial
from trace187 import save_once

DEST = OLD.parent/'theta_d211'
S = Z**6-2*Z**5-20*Z**4+25*Z**3+126*Z**2-60*Z-216
K = NumberField(S, 'a')
U = PolynomialRing(K, 'X')


def discover(f):
    """Use a subfield embedding and the trace pairing to find a short witness."""
    g, t = pari(f).nfsubfields(6)[0]
    m, = pari(S).nfisisom(g)
    w = pari.Mod(m, g).lift().subst('z', t)
    w = pari.Mod(w, pari(f)).lift()
    A = NumberField(f, 'b')
    u = A(list(reversed(w.Vec())))
    assert not S(u)
    T = matrix(QQ, 6, 6, lambda i, j: (K.gen()**(i+j)).trace())
    tc, c = [K(8)], [K.one()]
    for i in range(1, 9):
        v = vector(QQ, [(u**j*A.gen()**i).trace() for j in range(6)])
        tc.append(K(list(T.solve_right(v))))
        c.append(-sum(tc[i-j]*c[j] for j in range(i))/i)
    return [[int(ZZ(3*x)) for x in a.list()] for a in reversed(c)]


def check(f, rows):
    assert f.is_monic() and f.degree() == 48
    assert f.change_ring(GF(5)).is_irreducible()
    assert len(rows) == 9 and all(len(r) <= 6 for r in rows)
    b = U([K(row)/3 for row in rows])
    assert b.degree() == 8 and b.is_monic()
    assert not U(f.list()) % b
    T = -b[7]
    assert all(c.is_integral() for c in b)
    assert T.minpoly().degree() == 6 and T.trace() == -f[47]
    return b


def report(witness):
    assert S.change_ring(GF(5)).is_irreducible() and S.number_of_real_roots() == 6
    result = dict(sextic=list(map(int, S)), discriminant=int(K.discriminant()))
    sums = []
    for p in [31, 673]:
        f, digest = input_polynomial(p)
        b = check(f, witness[str(p)])
        T = -b[7]
        sums.append(T)
        h = T.minpoly()
        g = h.change_ring(GF(2))
        x = g.parent().gen()
        assert g == x**4*(x+1)**2
        result[str(p)] = dict(input_sha256=digest, triple_trace=list(map(int, (3*T).list())),
                              trace_minpoly=list(map(int, h)))
    result['joint_index'] = int(K.order(sums).index_in(K.maximal_order()))
    assert result['joint_index'] == 165888
    return result


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    path = DEST/'octics.json'
    if sys.argv[1:] == ['--discover']:
        data = {str(p): discover(input_polynomial(p)[0]) for p in [31, 673]}
        report(data)
        save_once(path, data)
    elif sys.argv[1:]:
        raise SystemExit('Optional argument is --discover')
    obj = report(json.loads(path.read_bytes()))
    save_once(DEST/'traces.json', obj)
    print(obj)
