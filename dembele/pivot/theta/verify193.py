"""Independent, bounded verification of the two Sylvester minors. Run with Sage."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import struct
import subprocess
import time

from sage.all import ZZ
from sage.env import SAGE_LOCAL
from discriminant193 import CACHE, DEST, SOURCE, DIGEST, check_invariants
from trace187 import save_once

N = 257
HEIGHT = 407
BOUND = N*(N-1)*HEIGHT + (2*N-1)*18
BLOCK = 4096


def produce(path,values):
    # The four proposed coordinates come from the CRT run. Derive the
    # input polynomial afresh with a hard-coded integer scaling formula.
    assert sha256(SOURCE.read_bytes()).hexdigest() == DIGEST
    p = json.loads(SOURCE.read_bytes())
    s = 2**31 * 3**24 * (7*701*2459*14423*1783867*5620469)**4
    assert len(p['coefficients']) == N+1 and s == 4*p['scale']
    def integer(f,z):
        nbytes = (abs(z).bit_length()+7)//8
        f.write(struct.pack('>i',-nbytes if z<0 else nbytes))
        f.write(abs(z).to_bytes(nbytes,'big'))
    with path.open('wb') as f:
        for j,c in enumerate(p['coefficients']):
            a,b,d = (int(t,16) for t in c)
            weight = N-j
            assert d>0
            x,r = divmod(a*s**weight,d)
            y,t = divmod(b*s**weight,d)
            assert r==t==0 and abs(x)+2*abs(y) <= 1<<(HEIGHT*weight)
            if not weight:
                assert (x,y)==(1,0)
            integer(f,x)
            integer(f,y)
        assert len(values) == 4
        for z in values:
            assert abs(z).bit_length()<=BOUND
            integer(f,z)


def independent(values,workers=3):
    start = time.monotonic()
    with TemporaryDirectory(dir=CACHE) as tmp:
        src = Path(tmp)/'input'
        exe = Path(tmp)/'verify'
        produce(src,values)
        prefix = Path(SAGE_LOCAL)
        subprocess.run(['cc','-O3','-std=c11','-Wall','-Wextra',f'-I{prefix}/include',
                        f'-L{prefix}/lib',f'-Wl,-rpath,{prefix}/lib',
                        str(Path(__file__).with_suffix('.c')),'-lflint','-lgmp','-o',str(exe)],check=True)
        def packet(i):
            first = (1<<59)+(i<<22)
            with src.open('rb') as f:
                data = subprocess.run([str(exe),str(first),str(BLOCK)],stdin=f,
                                      stdout=subprocess.PIPE,check=True).stdout
            primes = list(map(int,data.split()))
            assert len(primes)==BLOCK and first<primes[0] and primes[-1]<first+(1<<22)
            assert all(p<q for p,q in zip(primes,primes[1:]))
            return primes
        packets = (BOUND+1)//(59*BLOCK)+1
        h=sha256()
        total=0
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for i,primes in enumerate(pool.map(packet,range(packets))):
                for p in primes:
                    assert (1<<59)<p<(1<<60) and p%8 in (1,7) and ZZ(p).is_prime(proof=True)
                    h.update(struct.pack('>Q',p))
                    total+=1
                if i%5==0 or i+1==packets:
                    print(i+1,'of',packets,'verified',round(time.monotonic()-start,1),flush=True)
        assert 59*total>BOUND+1
        return dict(primes=total,prime_list_sha256=h.hexdigest(),lower_bound_exponent=59*total,
                    coordinate_bound_exponent=BOUND,input_sha256=sha256(src.read_bytes()).hexdigest())


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    cache=json.loads((CACHE/'result.json').read_text())
    assert cache['source']==DIGEST
    values=[int(v,16) for v in cache['coordinates']]
    summary=json.loads((DEST/'discriminant.json').read_text())
    assert summary['source']==DIGEST
    for key,value in check_invariants(values).items():
        assert value==summary[key],key
    receipt=independent(values)
    save_once(DEST/'independent.json',receipt)
    print(receipt)
