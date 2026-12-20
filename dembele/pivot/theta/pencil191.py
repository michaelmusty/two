"""Exact det(X B - C) in Z[sqrt(2)] by split-prime CRT. Run with Sage."""
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

import gmpy2 as g
from sage.all import GF, PolynomialRing, ZZ, matrix, prime_range
from sage.env import SAGE_LOCAL

from trace187 import P, save_once
from verify188 import generator

SRC = Path(__file__).with_name("pencil191.c")
START = 1<<58


def compile_worker(path):
    prefix = Path(SAGE_LOCAL)
    subprocess.run(["cc","-std=c11","-Wall","-Wextra","-O3",f"-I{prefix}/include",
                    f"-L{prefix}/lib",f"-Wl,-rpath,{prefix}/lib",str(SRC),
                    "-lflint","-lgmp","-o",str(path)],check=True)


def upper(n):
    for s in range(2):
        for i in range(n):
            for j in range(i,n):
                yield s,i,j


def write_input(path,n,pairs):
    """The product of row sums bounds each coordinate of every coefficient."""
    assert 1<=n<=257 and len(pairs)==n*(n+1)
    rows = [0]*n
    h = sha256()
    with path.open("wb") as f:
        header = f"{n}\n".encode()
        f.write(header)
        h.update(header)
        for (_,i,j),(a,b) in zip(upper(n),pairs):
            assert max(abs(a),abs(b)).bit_length()<4096
            weight = abs(a)+2*abs(b)
            rows[i] += weight
            if i!=j:
                rows[j] += weight
            line = f"{a} {b}\n".encode()
            h.update(line)
            f.write(line)
    assert min(rows)>0
    return prod(rows),h.hexdigest()


def merge(left,right):
    m,u = left
    n,v = right
    inv = g.invert(m,n)
    assert len(u)==len(v)
    return m*n,[x+m*((y-x)*inv%n) for x,y in zip(u,v)]


def crt_rows(n,src,cache,total):
    """Save completed groups of prime residues. An incomplete group can be redone."""
    fmt = struct.Struct("<"+"Q"*(1+2*(n+1)))
    prev = START
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"pencil"
        for start in range(0,total,128):
            need = min(total-start,128)
            path = cache/f"{start:05d}.bin"
            if not path.exists():
                if not exe.exists():
                    compile_worker(exe)
                with src.open("rb") as f:
                    raw = subprocess.run([str(exe),str(prev),str(need)],stdin=f,
                                         check=True,stdout=subprocess.PIPE).stdout
                body = b"".join(fmt.pack(*map(int,row.split())) for row in raw.splitlines())
                assert len(body)==fmt.size*need
                part = path.with_suffix(".part")
                part.write_bytes(sha256(body).digest()+body)
                part.replace(path)
            packet = path.read_bytes()
            body = packet[32:]
            assert len(body)==fmt.size*need and sha256(body).digest()==packet[:32]
            for p,*coords in fmt.iter_unpack(body):
                assert prev<p<2*START and p%8 in (1,7) and ZZ(p).is_prime(proof=True)
                assert max(coords)<p
                prev = p
                yield g.mpz(p),coords
            print("Split primes",start+need,"of",total,flush=True)


def exact(n,pairs,cache):
    cache.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=cache) as tmp:
        src = Path(tmp)/"input"
        bound,inputs = write_input(src,n,pairs)
        ident = sha256((inputs+sha256(SRC.read_bytes()).hexdigest()).encode()).hexdigest()
        directory = cache/ident
        directory.mkdir(exist_ok=True)
        total = ((2*bound).bit_length()+57)//58
        stack = []
        for j,z in enumerate(crt_rows(n,src,directory,total),1):
            while j%2==0:
                z = merge(stack.pop(),z)
                j //= 2
            stack.append(z)
        while len(stack)>1:
            right = stack.pop()
            stack.append(merge(stack.pop(),right))
        (mod,coords), = stack
    assert mod>2*bound
    v = [x if x<=mod//2 else x-mod for x in coords]
    assert max(map(abs,v))<=bound
    det = list(zip(v[::2],v[1::2]))
    assert len(det)==n+1 and any(det[-1])
    return det,dict(matrix_sha256=inputs,cache_id=ident,split_primes=total,
                    modulus_bits=mod.bit_length(),bound_bits=bound.bit_length())


def monic(det,scale):
    """Divide by the leading coefficient and undo scaling of the roots."""
    u,v = map(g.mpz,det[-1])
    norm = u*u-2*v*v
    assert norm and scale>0
    power = g.mpz(1)
    answer = []
    for a,b in reversed(det):
        x,y,q = a*u-2*b*v,b*u-a*v,norm*power
        h = g.gcd(x,y,q)
        if q<0:
            h = -h
        answer.append((x//h,y//h,q//h))
        power *= scale
    assert answer[0]==(1,0,1)
    return answer[::-1]


def check_local(det,coeff,scale,n):
    m = P**n
    root = generator(n)[2]
    u,v = det[-1]
    lead = int((u+v*root)%m)
    assert lead%P and scale%P and len(coeff)==len(det)
    for j,((a,b),c) in enumerate(zip(reversed(det),reversed(coeff))):
        assert (a+b*root-lead*c*pow(scale,j,m))%m==0,j


def specialize(pairs,n,q,r):
    field = GF(q)
    B,C = matrix(field,n,n),matrix(field,n,n)
    for (s,i,j),(a,b) in zip(upper(n),pairs):
        A = (B,C)[s]
        A[i,j] = A[j,i] = (a+b*r)%q
    return B,C


def check_evaluations(det,pairs):
    """Independent direct determinants at small split primes."""
    n = len(det)-1
    for q in (673,1009):
        r = int(GF(q)(2).sqrt())
        for root in (r,q-r):
            B,C = specialize(pairs,n,q,root)
            for t in (-1,0,1):
                value = 0
                for a,b in reversed(det):
                    value = (value*t+a+b*root)%q
                assert int((t*B-C).det())==int(value)


def irreducible_reduction(coeff,limit=2000):
    """A monic irreducible reduction at one degree-one prime suffices."""
    for q in map(int,prime_range(3,limit)):
        if q%8 not in (1,7) or any(d%q==0 for _,_,d in coeff):
            continue
        field = GF(q)
        R = PolynomialRing(field,"x")
        r = int(field(2).sqrt())
        for root in (r,q-r):
            vals = [int((x+y*root)%q)*pow(int(d%q),-1,q)%q for x,y,d in coeff]
            f = R(vals)
            assert f.is_monic() and f.degree()==len(coeff)-1
            if f.is_irreducible():
                return dict(prime=q,sqrt2=root,coefficients=vals)
    return None


def run(pairs,scale,report,dest):
    n = len(report["coefficients"])-1
    assert n==257
    det,info = exact(n,pairs,dest/"backup"/"crt")
    check_local(det,report["coefficients"],scale,report["precision"])
    check_evaluations(det,pairs)
    coeff = monic(det,scale)
    result = dict(source=report["sha256"],scale=scale,crt=info,
                  convention="constant first, signed hex [x,y,d] for (x+y*sqrt(2))/d, unscaled roots",
                  leading_determinant_hex=[hex(x) for x in det[-1]],
                  coefficients=[[hex(z) for z in c] for c in coeff])
    save_once(dest/"polynomial257.json",result)
    print("Exact determinant quotient checked against all local coefficients.",flush=True)
    witness = irreducible_reduction(coeff)
    save_once(dest/"irreducibility.json",dict(matrix_sha256=info["matrix_sha256"],
                                             search_below=2000,witness=witness))
    print("Irreducible reduction prime",witness and witness["prime"],flush=True)
    return coeff
