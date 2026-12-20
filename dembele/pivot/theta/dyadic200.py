"""D200. Check the Hecke multiplicities and the entire dyadic square-class action.

The arithmetic here checks inputs to the proof. It doesn't compute a modular
Galois representation, its extension class or a global lift.
"""
from hashlib import sha256
import json
from pathlib import Path
import re

from sage.all import GF, Integers, PolynomialRing, ZZ, identity_matrix, matrix, vector
from trace187 import save_once

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data/computed'
DEST = ROOT / 'pivot/results/theta_d200'
F2 = GF(2)


def hecke():
    files = ['levelraise_p2k_charpolys.m', 'stable_graph_brandt.json', 'constituents.json']
    data = {name: (DATA / name).read_bytes() for name in files}
    R = PolynomialRing(ZZ, 'z')
    z = R.gen()
    first = data[files[0]].decode().splitlines()[2].rstrip(' ,')
    assert re.fullmatch(r'[0-9 z*^+\-]+', first)
    raw = R(first)
    T = matrix(ZZ, json.loads(data[files[1]])['matrix'])
    assert T.dimensions() == (58, 58) and raw.degree() == 58
    p, r = raw.quo_rem(z - 32)
    q, s = T.charpoly('z').quo_rem(z - 3)
    assert r == s == 0
    a, b = list(p.factor()), list(q.factor())
    assert all(f.is_monic() and f.is_irreducible() for f, _ in a + b)
    x = p.change_ring(F2).parent().gen()
    octics = [x**8+x**4+x**3+x+1, x**8+x**6+x**5+x**2+1]
    assert all(f.is_irreducible() for f in octics)
    assert p.change_ring(F2) == x**41 * octics[0]*octics[1]
    assert q.change_ring(F2) == x**41 * (x**2+x+1)**8
    # A simple Q[T31]-summand of degree d must use d dimensions
    # of ONE rational T2-primary space since the two operators commute.
    capacities = {f: int(f.degree()*n) for f, n in b}
    pairs = []
    for d in (32, 16):
        [(g, n)] = [(f, e) for f, e in a if f.degree() == d]
        assert n == 1 and g.change_ring(F2) == (x**32 if d == 32 else octics[0]*octics[1])
        [h] = [f for f, remaining in capacities.items() if remaining >= d and d % f.degree() == 0]
        assert capacities[h] == d
        capacities[h] -= d
        if d == 16:
            assert h == z**2-z-1
        pairs.append(dict(degree31=d, factor2=str(h), multiplicity2=int(d // h.degree())))
    traces = json.loads(data[files[2]])['traces']['31']
    orbits = []
    for key, f in zip(('q1', 'q2'), octics):
        k = GF(256, name='w', modulus=f)
        values = [k.from_integer(traces[str(i)][key]['polynomial_mask']) for i in range(1, 9)]
        assert all(t**4 == values[(i+2) % 8] for i, t in enumerate(values))
        assert all(t.minpoly().degree() == 8 for t in values)
        assert len(set(values)) == 8
        orbits.append([int(t.to_integer()) for t in values])
    def degrees(factors):
        return sorted([int(f.degree()), int(n)] for f, n in factors)
    return dict(sha256={name: sha256(buf).hexdigest() for name, buf in data.items()},
                degree_multiplicity_31=degrees(a), degree_multiplicity_2=degrees(b),
                forced_pairs=pairs, traces_at_31=orbits)


class UnitClasses:
    """Units modulo squares and U_16. Use beta^16 O_M = 4 O_M.

    The unramified generator t = zeta_7 + zeta_7^-1 has Frobenius
    t |-> t^2 - 2. The cyclotomic octic modulo 4 is just X^8+2.
    """
    def __init__(self):
        R = PolynomialRing(Integers(4), 'z')
        z = R.gen()
        A = R.quotient(z**3+z**2-2*z-1, 't')
        t = A.gen()
        P = PolynomialRing(A, 'X')
        self.B = P.quotient(P.gen()**8+2, 'b')
        b = self.B.gen()
        self.t, self.b = t, b
        assert b**16 == 0 and b**15 != 0 and b**8 == 2
        self.indices = [(j, i) for j in range(1, 16, 2) for i in range(3)]
        self.generators = self.units(t, b)
        # Square root of a residue in F8 is its fourth power.
        self.squares = {(j, i): (1+b**(j//2)*t**(4*i))**2
                        for j in range(2, 16, 2) for i in range(3)}

    def units(self, t, b):
        return [1+b**j*t**i for j, i in self.indices]

    def coordinates(self, u):
        """Eliminate even layers by squares, odd layers by generators."""
        bits = []
        for j in range(1, 16):
            coeff = (u-1).lift()[j % 8].lift()
            for i in range(3):
                v = int(coeff[i]) >> (j // 8) & 1
                if j % 2:
                    if v:
                        u *= self.generators[len(bits)]
                    bits.append(v)
                elif v:
                    u *= self.squares[j, i]
        assert u == 1
        return vector(F2, bits)

    def action(self):
        def columns(t, b):
            return matrix(F2, [self.coordinates(u) for u in self.units(t, b)]).transpose()
        C = columns(self.t**2-2, self.b)
        tau = columns(self.t, self.b**3-3*self.b)
        I = identity_matrix(F2, 24)
        assert C**3 == tau**8 == I and tau*C == C*tau
        return C, tau


def filtration():
    C, tau = UnitClasses().action()
    I = identity_matrix(F2, 24)
    # The norm kernel removes the trivial C-module, including the
    # valuation and unramified directions omitted by the unit quotient.
    norm = I + C + C**2
    Y = norm.right_kernel().basis_matrix().transpose()
    k = GF(4, name='w')
    eig = (C.change_ring(k)-k.gen()*identity_matrix(k, 24)).right_kernel()
    A = eig.basis_matrix().transpose()
    rows = []
    for i in range(9):
        N = (tau-I)**i
        # Each image equals the intersection with the indicated depth
        # filtration, tested by inclusion and an independent rank count.
        for B, dim in ((Y, 16-2*i), (A, 8-i)):
            image = N.change_ring(B.base_ring())*B
            assert image[:3*i, :].is_zero()
            assert image.rank() == B.ncols()-B[:3*i, :].rank() == dim
        rows.append(dict(conductor_bound=16-2*i, binary_dimension=16-2*i,
                         eigen_dimension=8-i))
    return rows


def report():
    return dict(hecke=hecke(), conductor_filtration=filtration())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'local.json', obj)
    print(obj['hecke']['forced_pairs'])
    print(obj['conductor_filtration'][:2])
