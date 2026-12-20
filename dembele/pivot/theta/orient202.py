"""Orient the Frobenius traces in a fixed copy of F256 by using all 43 quartic sums."""
from hashlib import sha256
import json
from math import comb, gcd

import numpy as np
from sage.all import GF, PolynomialRing

from audit196 import DEST as D196, rows
from binary194 import INF, MUL, INV, GAMMA, circle, minimal, detexp
from bounds190 import recover, box
from check195 import coordinates, sym
from cross194 import M, N, P, DEST as D194, classes, grouped, orbit
from discriminant193 import DIGEST, integral
from frobenius193 import ORBIT
from match194 import triples, traces
from trace187 import save_once
from verify188 import generator

DEST = D194.parent/'theta_d202'
LABELS, INDEX = classes()
GENERATORS = {31: [1, 2, 0, -4, 0, 1], 97: [1, -12, -4, 19, 1, -8, 0, 1]}


def sigma(x):
    return -x**3+3*x


def sqrt2(x):
    return x**4-4*x**2+2


def primes(p):
    """Evaluate beta at the eight primes, numbered as in Magma script 12."""
    [b] = [t for t in range(p) if (sqrt2(t)**2-2) % p == 0 and
           sum(x*t**i for i, x in enumerate(GENERATORS[p])) % p == 0]
    roots = [b]
    for _ in range(7):
        roots.append(sigma(roots[-1]) % p)
    assert sigma(roots[-1]) % p == b and len(set(roots)) == 8
    return [b]+roots[:0:-1]  # beta mod sigma^i(q) = sigma^-i(beta) mod q


def get_poly(p, r):
    _, poly = integral()
    return PolynomialRing(GF(p), 'X')([int((a+r*b) % p) for a, b in poly])

def interpolate():
    """Choose a place of F over the D194 place of K, then form Lagrange weights."""
    a = generator(N)[2]
    b = min(t for t in range(P) if (sqrt2(t)-a) % P == 0)
    for _ in range(N.bit_length()):
        b = (b-(sqrt2(b)-a)*pow(4*b**3-8*b, -1, M)) % M
    roots = []
    for _ in range(4):
        assert (sqrt2(b)-a) % M == 0
        roots.append(b)
        b = sigma(sigma(b) % M) % M
    assert b == roots[0] and len(set(t % P for t in roots)) == 4
    lagrange = []
    for a in roots:
        v = [1]
        for b in roots:
            if a != b:
                v = [(x-y*b)*pow(a-b, -1, M) % M for x, y in zip([0]+v, v+[0])]
        lagrange.append(v)
    return roots, list(zip(*lagrange))


def orient(raw):
    assert raw['source'] == DIGEST and raw['precision'] == N and raw['labels'] == LABELS
    q = raw['quartics']
    roots, weights = interpolate()
    assert box(384)[4] >= 1670
    counts = {}
    for step in (-1, 1):
        vals = [None]*43
        for slots in grouped(LABELS, INDEX, 2):
            for j, i in enumerate(slots):
                w = [q[slots[(j+k*step) % len(slots)]] for k in range(4)]
                v = [sum(x*y for x, y in zip(row, w)) % M for row in weights]
                pairs = [recover(t, 1, N, 384) for t in v]
                if None not in pairs and max(abs(x).bit_length() for a in pairs for x in a) <= 1670:
                    assert [recover(t, 1, N, 448) for t in v] == pairs
                    vals[i] = [list(pair) for pair in pairs]
        counts[str(step)] = sum(v is not None for v in vals)
    assert counts == {'-1': 11, '1': 43}
    return dict(beta_mod_673=roots[0] % P, fits=counts, labels=LABELS, coefficients=vals)


def target(vals, p, b):
    return [sum(b**i*(x+sqrt2(b)*y) for i, (x, y) in enumerate(v)) % p for v in vals]


def ratio_table():
    a = np.zeros((256, 256), dtype=np.uint8)
    for x in range(1, 256):
        for y in range(1, 256):
            if x != y:
                a[x, y] = INDEX[MUL[x][INV[y]]]
    return a


TABLE = ratio_table()


def slots(z, ii, jj, kk):
    """Class for {z[0],z[i],z[j],z[k]} after moving z[0] to infinity."""
    if z[0] != INF:
        z = [0 if a == INF else INV[a ^ z[0]] for a in z]
    y = np.array(z, dtype=np.uint16)
    return TABLE[y[ii] ^ y[jj], y[ii] ^ y[kk]]


def character(trace, a):
    """Evaluate a polynomial mask in the fixed label field."""
    u = 0
    for bit in bin(trace)[2:]:
        u = MUL[u][a] ^ int(bit)
    return u


def long_cycle(p, r, n, want):
    f = get_poly(p, r)
    indices = triples(n)
    vals = traces(f, p, n, indices)
    row, tr = circle(n)
    hits = []
    # On the regular 257-cycle negation of the speed is a conjugacy.
    # On the 255-cycle negation also swaps the two ordered fixed points.
    for m in range(1, 255 if n == 255 else 129):
        if gcd(m, n) != 1:
            continue
        z = [row[m*i % n] for i in range(n)]
        if n == 255:
            z += [0, INF]
        s = slots(z, *indices[:3])
        sums = np.bincount(s, weights=vals).astype(np.int64) % p
        if sums.tolist() == want:
            # A split-torus multiplier plus its inverse is trace SQUARED.
            t = tr[m]
            if n == 255:
                for _ in range(7):
                    t = MUL[t][t]
                assert MUL[t][t] == tr[m]
            hits.append((m, t))
    assert len(hits) == 1, hits
    return hits[0]


def five_orbits():
    """Align five 51-cycles using the cubic colors, without Hecke input."""
    from sage.all import pari
    p, r, n = 97, 83, 51
    f = get_poly(p, r)
    factors = list(f.factor())
    assert all(e == 1 for g, e in factors)
    fs = sorted([g for g, _ in factors if g.degree() == n], key=lambda g: list(map(int, g.list())))
    fixed = sorted(int(-g[0]) for g, _ in factors if g.degree() == 1)
    assert len(fixed) == 2 and len(fs) == 5
    h = fs[0]
    R = h.parent()
    x = R.gen()
    w = pari.ffgen(pari.Mod(1, p)*pari(h), 'w')
    reps = []
    for g in fs:
        y = pari.ffgen(pari.Mod(1, p)*pari(g), 'y')
        u = R(str(pari.ffmap(pari.ffembed(y, w), y)).replace('w', 'X'))
        assert g(u) % h == 0
        # A canonical representative independent of PARI's embedding.
        roots = []
        for _ in range(n):
            roots.append(u)
            u = pow(u, p, h)
        assert u == roots[0] and len(set(roots)) == n
        reps.append(min(roots, key=lambda v: list(map(int, v.list()))))
    assert reps[0] == x

    def powers(z, count):
        out = np.zeros((count, n))
        v = R.one()
        for i in range(count):
            out[i, :v.degree()+1] = [int(t) for t in v]
            v = v*z % h
        return out

    V = [powers(z, 257) for z in reps+list(map(R, fixed))]
    F = powers(pow(x, p, h), n)
    path = D196/'cache/input.bin'
    proof = json.loads((D196.parent/'theta_d198/labels.json').read_bytes())['proof_data']
    assert sha256(path.read_bytes()).hexdigest() == proof
    poly, B, C, _, t = rows(path)
    g, U = coordinates(p, r, poly, B+C)
    assert U is not None and R(g.astype(int).tolist()) == f
    omega = 35
    assert (omega**2+omega+1) % p == 0
    T = sym([(a+r*b+omega*(c+r*d)) % p for a, b, c, d in t])
    H = (U@T % p)@U.T % p
    # q(x_i,y) for each of the five representatives y and the two
    # fixed roots. Frobenius acts only on the first tensor factor.
    sums = np.add.outer(np.arange(n), np.arange(n)).ravel()

    def multiply(A):
        v = np.bincount(sums, weights=A.ravel()) % p
        return R(v.astype(int).tolist()) % h

    def conjugates(j):
        A = (V[0].T@H % p)@V[j] % p
        values = []
        for _ in range(n):
            values.append(multiply(A))
            A = F.T@A % p
        return values

    qi = conjugates(6)  # second fixed root goes to infinity
    fixed_pair = multiply((V[6].T@H % p)@V[5] % p)
    signatures = []
    for j in range(5):
        qj = multiply((V[j].T@H % p)@V[5] % p)
        colors = []
        for i, q in enumerate(conjugates(j)):
            if j == i == 0:
                colors.append(None)
                continue
            a, b = q*fixed_pair % h, qi[i]*qj % h
            assert a and b
            [color] = [e for e in range(3) if a == b*(omega**e)]
            colors.append(color)
        signatures.append(colors)

    def signature(row, z):
        return [None if x == z else (detexp(x, z)-detexp(0, z)) % 3 for x in row]

    candidates = []
    for m in range(1, n):
        if gcd(m, n) != 1:
            continue
        row = [GAMMA[i*m*5 % 255] for i in range(n)]
        if signature(row, 1) != signatures[0]:
            continue
        starts = [[z for z in range(1, 256) if signature(row, z) == s] for s in signatures]
        if all(starts):
            assert all(len(a) == 1 for a in starts)
            z = [MUL[a][t] for [a] in starts for t in row]+[0, INF]
            if len(set(z)) == 257:
                candidates.append((m, z))
    assert candidates
    # A matrix of all roots in a common polynomial basis.
    A = np.zeros((257, n))
    for j in range(5):
        a = V[j][1]
        for i in range(n):
            A[j*n+i] = a
            a = a@F % p
        assert np.array_equal(a, V[j][1])
    A[-2:, 0] = fixed
    return h, A, candidates, proof


def short_cycle(want):
    """Trace products on 51-cycles, with weight 12/k for each marked 4-set."""
    p, n = 97, 51
    h, A, candidates, proof = five_orbits()
    coeff = list(reversed([int(x) for x in h]))
    S = [n]
    for j in range(1, 4*n):
        s = sum(coeff[k]*S[j-k] for k in range(1, min(j, n+1)))
        if j <= n:
            s += j*coeff[j]
        S.append(-s % p)
    windows = np.lib.stride_tricks.sliding_window_view
    S = np.array(S, dtype=np.float64)
    totals = np.zeros((len(candidates), 43), dtype=np.int64)
    counts = np.zeros_like(totals)
    assert 257*p*p < 2**53 and comb(257, 4)*p*12 < 2**53
    for a in range(0, 255, n):
        # The first occupied moving cycle supplies the marked point a.
        s = windows(S, n)@A[a] % p
        D = (A@windows(s, n).T.copy()) % p
        for b in range(a+1, 255):
            ij = np.triu_indices(256-b, 1)
            i, j = ij[0]+(b+1), ij[1]+(b+1)
            k = (1+int(b < a+n))+(i < a+n).astype(int)+(j < a+n)
            weight = 12//k
            B = A[b+1:]
            X = ((B@windows(D[b], n)[:n].copy()) % p)@B.T
            values = X[ij].astype(np.int64) % p
            for row, (_, z) in enumerate(candidates):
                classes = slots(z[a:], b-a, i-a, j-a)
                counts[row] += np.bincount(classes, weights=weight, minlength=43).astype(np.int64)
                totals[row] += np.bincount(classes, weights=weight*values, minlength=43).astype(np.int64)
    assert all((n*v == [12*257*256*255*len(orbit(t))//24 for t in LABELS]).all() for v in counts)
    totals = totals*pow(12, -1, p) % p
    assert all(int(sum(v)) % p == int(get_poly(p, 83)[253]) for v in totals)
    [(m, z)] = [a for a, v in zip(candidates, totals) if v.tolist() == want]
    t = z[1] ^ INV[z[1]]
    for _ in range(7):
        t = MUL[t][t]
    assert MUL[t][t] == z[1] ^ INV[z[1]]
    return m, t, dict(proof_data=proof, speeds=[i for i, _ in candidates],
                      representatives=z[:255:51])


def fourth(t):
    u = MUL[t][t]
    return MUL[u][u]


def compute():
    raw = (D194/'quartics.json').read_bytes()
    data = orient(json.loads(raw))
    data['quartics_sha256'] = sha256(raw).hexdigest()
    records = []
    for p in (31, 97):
        betas = primes(p)
        values = []
        speeds = []
        for i, n in enumerate((255 if p == 31 else 51, 257)):
            b = betas[i]
            r = sqrt2(b) % p
            want = target(data['coefficients'], p, b)
            if n == 51:
                assert r == 83
                m, t, data['cycle51'] = short_cycle(want)
            else:
                m, t = long_cycle(p, r, n, want)
            values.append(t)
            speeds.append(m)
        for i in range(6):
            values.append(fourth(values[i]))
        assert list(map(fourth, values[-2:])) == values[:2]
        records.append(dict(p=p, beta=betas, speeds=speeds, traces=values))
    data['records'] = records
    return data


def compare(data):
    raw = ORBIT.read_bytes()
    hecke = json.loads(raw)
    assert hecke['field_models']['q2_polynomial_mask'] == 357
    # Index one at 31 determines the coefficient embedding. Its trace
    # is the residue of the variable in the second octic.
    alpha = data['records'][0]['traces'][0]
    assert minimal(alpha) == 357
    for row in data['records']:
        traces = hecke['traces'][str(row['p'])]
        masks = [traces[str(i)]['q2']['polynomial_mask'] for i in range(1, 9)]
        assert row['traces'] == [character(t, alpha) for t in masks]
        row['q2_masks'] = masks
    data['q2_generator'] = alpha
    data['hecke_sha256'] = sha256(raw).hexdigest()
    return data


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    data = compute()
    for row in data['records']:
        print(row)
    compare(data)
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'oriented.json', data)
    print('One coefficient embedding for 16 traces. Generator mask', data['q2_generator'])
