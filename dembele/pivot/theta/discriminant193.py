"""Exact discriminant and first principal subresultant in Z[sqrt(2)].

Run with sage -python. Cached rows are split-prime residue pairs.
No factoring of large integers is needed.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import json
import shutil
import struct
import subprocess
import time

import gmpy2 as g
from sage.env import SAGE_LOCAL

from trace187 import save_once

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/'results/theta_d191/polynomial257.json'
DEST = ROOT.parent/'results/theta_d193'
WORKER = ROOT/'subresultants193.c'
CACHE = DEST/'cache'
DIGEST = '5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df'
FMT = struct.Struct('<5Q')
BLOCK = 2048
FIRST = 1 << 60
STEP = 1 << 21


def integral():
    raw = SOURCE.read_bytes()
    assert sha256(raw).hexdigest() == DIGEST
    data = json.loads(raw)
    scale = 4*data['scale']
    out = []
    power = g.mpz(1)
    for row in reversed(data['coefficients']):
        a,b,d = [g.mpz(x,16) for x in row]
        q,r = divmod(power,d)
        assert d > 0 and r == 0
        out.append((a*q,b*q))
        power *= scale
    assert len(out) == 258 and out[0] == (1,0)
    return scale,out[::-1]


def bound_bits(poly):
    # Each product in either truncated Sylvester determinant has total
    # weight <= n*(n-1). Give the coefficient of X^(n-i) weight i.
    n = len(poly)-1
    h = max(((abs(a)+2*abs(b)).bit_length()+i-1)//i
            for i,(a,b) in enumerate(reversed(poly)) if i)
    return h*n*(n-1)+(2*n-1)*(n.bit_length()+(2*n-1).bit_length())


def build(exe):
    prefix = Path(SAGE_LOCAL)
    subprocess.run(['cc','-O3','-std=c11','-Wall','-Wextra',f'-I{prefix}/include',
                    f'-L{prefix}/lib',f'-Wl,-rpath,{prefix}/lib',str(WORKER),
                    '-lflint','-lgmp','-o',str(exe)],check=True)


def encode(poly):
    return (str(len(poly)-1)+'\n'+''.join(f'{a:x} {b:x}\n' for a,b in poly)).encode()


def packet(exe,src,i,folder):
    path = folder/f'{i:04d}.bin'
    start = FIRST+STEP*i
    if not path.exists():
        with src.open('rb') as f:
            out = subprocess.run([str(exe),str(start),str(BLOCK)],stdin=f,
                                 stdout=subprocess.PIPE,check=True).stdout
        body = b''.join(FMT.pack(*map(int,row.split())) for row in out.splitlines())
        tmp = path.with_suffix('.part')
        tmp.write_bytes(sha256(body).digest()+body)
        tmp.replace(path)
    blob = path.read_bytes()
    assert sha256(blob[32:]).digest() == blob[:32]
    rows = list(FMT.iter_unpack(blob[32:]))
    assert BLOCK-2 <= len(rows) <= BLOCK
    prev = start
    for p,*v in rows:
        assert prev < p < start+STEP and p%8 in (1,7) and max(v)<p
        prev = p
    return rows


def merge(x,y):
    m,*u = x
    n,*v = y
    s = g.invert(m,n)
    return (m*n,*(a+m*((b-a)*s % n) for a,b in zip(u,v)))


def residues(poly,workers):
    start = time.monotonic()
    bits = bound_bits(poly)
    data = encode(poly)
    tag = sha256(data+WORKER.read_bytes()+str((FIRST,STEP,BLOCK)).encode()).hexdigest()
    folder = CACHE/tag
    folder.mkdir(parents=True,exist_ok=True)
    count = (bits+1)//(60*(BLOCK-2))+1
    assert FIRST+STEP*count < 2**61
    print('Bound bits',bits,'packets',count,'cache',tag,flush=True)
    with TemporaryDirectory(dir=CACHE) as tmp:
        exe,src = Path(tmp)/'worker',Path(tmp)/'input'
        build(exe)
        src.write_bytes(data)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for i,rows in enumerate(pool.map(lambda j: packet(exe,src,j,folder),range(count))):
                if i%10 == 0 or i+1 == count:
                    print(i+1,'of',count,'elapsed',round(time.monotonic()-start,1),flush=True)
                yield from rows


def combine(rows):
    stack = []
    h = sha256()
    for count,row in enumerate(rows,1):
        h.update(FMT.pack(*row))
        x = tuple(map(g.mpz,row))
        j = count
        while j%2 == 0:
            x = merge(stack.pop(),x)
            j //= 2
        stack.append(x)
    x = stack.pop()
    while stack:
        x = merge(stack.pop(),x)
    m,*v = x
    return m,tuple(a if 2*a <= m else a-m for a in v),count,h.hexdigest()


def write_exact(poly,workers):
    m,values,count,digest = combine(residues(poly,workers))
    bound = bound_bits(poly)
    assert m.bit_length() > bound+1 and all(abs(a).bit_length()<=bound for a in values)
    cache = CACHE/'result.json'
    save_once(cache,dict(source=DIGEST,bound_bits=bound,modulus_bits=m.bit_length(),
                         primes=count,residues_sha256=digest,coordinates=[hex(a) for a in values]))
    print('Reconstructed',count,'primes',m.bit_length(),'bits',flush=True)
    return values


def check_invariants(values):
    a,b,c,d = map(g.mpz,values)
    assert a and b and c and d
    norm = a*a-2*b*b
    r = g.isqrt(norm)
    assert r*r==norm
    for sign in (1,-1):
        z = (a+sign*r)//2
        if z>0 and g.is_square(z):
            u = g.isqrt(z)
            v = b//(2*u)
            if u*u+2*v*v==a and 2*u*v==b:
                break
    else:
        raise ArithmeticError('Discriminant is not a square')
    other = c*c-2*d*d
    common = g.gcd(norm,other)
    exponent = common.bit_length()-1
    assert common == 1<<exponent
    def digest(x):
        return sha256(hex(x).encode('ascii')).hexdigest()
    return dict(coordinate_bits=[abs(x).bit_length() for x in values],
                coordinate_sha256=[digest(x) for x in values],
                square_root_sha256=[digest(u),digest(v)],
                discriminant_square=True, norm_v2=[int(g.bit_scan1(abs(x))) for x in (norm,other)],
                norm_gcd_power_of_two=exponent, odd_part=1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=3)
    args = parser.parse_args()
    assert 1 <= args.workers <= 6
    CACHE.mkdir(exist_ok=True,parents=True)
    assert shutil.disk_usage(CACHE).free > 2**30
    scale,poly = integral()
    values = write_exact(poly,args.workers)
    result = json.loads((CACHE/'result.json').read_bytes())
    del result['coordinates']
    result.update(scale=scale,**check_invariants(values))
    save_once(DEST/'discriminant.json',result)
    print('Square discriminant. GCD of norms = 2^%s'%result['norm_gcd_power_of_two'])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
