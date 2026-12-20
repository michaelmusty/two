"""Height guarantee and streaming input for a bounded proof of the cubic identity."""
from hashlib import sha256
from math import prod
import json
import struct

import gmpy2 as g
from sage.all import ZZ
from check195 import inputs
from cubic195 import DIGEST,DEST as D195
from trace187 import save_once

DEST=D195.parent/'theta_d196'
CACHE=DEST/'cache'
N=257
PACKET=64
EXP=60
STRIDE=3072


def weight(v):
    return sum(a*abs(int(x)) for a,x in zip((1,2,2,4),v))


def bounds(f,bc,c,t):
    assert len(f)==N+1 and f[-1]==(1,0)
    assert len(bc)==N*(N+1) and len(c)==N and len(t)==N*(N+1)//2
    R=1<<408
    assert all(weight(v)<=1<<(407*(N-i)) for i,v in enumerate(f))
    assert sum(weight(f[i])*R**i for i in range(N))<R**N
    derivative=sum(i*weight(f[i])*R**(i-1) for i in range(1,N+1))
    rows=[0]*N
    k=0
    for i in range(N):
        for j in range(i,N):
            w=R*weight(bc[k])+4*weight(bc[k+len(t)])
            rows[i]+=w
            if i!=j:
                rows[j]+=w
            if i==0:
                rows[j]+=R*weight(bc[k])
            k+=1
    H=prod(rows)
    d=H//(R**N)
    G=N*(H//R)
    q=G**2*max(map(weight,t))
    b=d**2*derivative**2*G*max(map(weight,c))
    bound=2*R*(q**3+b**2)
    bits=bound.bit_length()
    count=(bits+EXP*PACKET-1)//(EXP*PACKET)
    assert EXP*PACKET*count>=bits
    return dict(radius_bits=408,pencil_bits=H.bit_length(),det_bits=d.bit_length(),
                adjugate_bits=G.bit_length(),pair_bits=q.bit_length(),single_bits=b.bit_length(),
                bound_bits=bits,prime_lower_exponent=EXP,packet=PACKET,packets=count,
                primes=count*PACKET)


def prime_list(count):
    p=((1<<EXP)//STRIDE)*STRIDE+1
    out=[]
    while len(out)<count:
        p+=STRIDE
        if g.is_prime(p) and ZZ(p).is_prime(proof=True):
            out.append(p)
    assert 1<<EXP<out[0]<out[-1]<1<<(EXP+1)
    return out


def export(path,groups):
    h=sha256()
    part=path.with_suffix('.part')
    with part.open('wb') as out:
        for rows in groups:
            for row in rows:
                for x in row:
                    x=int(x)
                    nbytes=(abs(x).bit_length()+7)//8
                    data=struct.pack('<i',-nbytes if x<0 else nbytes)+abs(x).to_bytes(nbytes,'little')
                    out.write(data)
                    h.update(data)
    if path.exists():
        assert sha256(path.read_bytes()).digest()==h.digest()
        part.unlink()
    else:
        part.replace(path)
    return h.hexdigest()


def main():
    CACHE.mkdir(exist_ok=True,parents=True)
    data=inputs()
    report=bounds(*data)
    print(report,flush=True)
    report['polynomial']=DIGEST
    report['data_sha256']=export(CACHE/'input.bin',data)
    primes=prime_list(report['primes'])
    text=''.join(f'{p}\n' for p in primes).encode()
    path=DEST/'primes.txt'
    if path.exists():
        assert path.read_bytes()==text
    else:
        path.write_bytes(text)
    report.update(primes_sha256=sha256(text).hexdigest(),first=primes[0],last=primes[-1])
    save_once(DEST/'bound.json',report)
    print(report,flush=True)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
