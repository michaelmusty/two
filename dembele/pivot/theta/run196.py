"""Standalone D196 verification. One atomic receipt per 64 primes."""
from concurrent.futures import ThreadPoolExecutor,wait,FIRST_COMPLETED
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import fcntl
import json
import os
import platform
import shutil
import subprocess
import time


def digest(path):
    h=sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            h.update(b)
    return h.hexdigest()


def atomic(path,data):
    b=(json.dumps(data,sort_keys=True,indent=2)+'\n').encode()
    if path.exists():
        assert path.read_bytes()==b
        return
    tmp=path.with_suffix('.part')
    with tmp.open('wb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)


def receipt(group,binding,primes):
    text=''.join(f'{p}\n' for p in primes).encode()
    return dict(binding=binding,group=group,first=primes[0],last=primes[-1],
                count=len(primes),stdout_sha256=sha256(text).hexdigest())


def accounting(bound,rows,binding,primes):
    assert bound['primes']==len(primes)==bound['packet']*bound['packets']
    assert all(1<<60<p<1<<61 and p%3072==1 for p in primes)
    assert all(a<b for a,b in zip(primes,primes[1:]))
    assert bound['prime_lower_exponent']==60
    assert 60*len(primes)>=bound['bound_bits']
    seen=set()
    for row in rows:
        i=row['group']
        assert type(i) is int and i not in seen and 0<=i<bound['packets']
        a=i*bound['packet']
        assert row==receipt(i,binding,primes[a:a+bound['packet']])
        seen.add(i)
    return sorted(set(range(bound['packets']))-seen)


def run(base,workers,stop,local_prefix):
    files=json.loads((base/'release.json').read_bytes())
    assert sorted(files)==['bound.json','cubic196.c','input.bin','primes.txt','run196.py']
    assert all(digest(base/n)==d for n,d in files.items())
    assert digest(Path(__file__))==files['run196.py']
    binding=digest(base/'release.json')
    bound=json.loads((base/'bound.json').read_bytes())
    assert bound['primes_sha256']==files['primes.txt'] and bound['data_sha256']==files['input.bin']
    primes=[int(p) for p in (base/'primes.txt').read_text().split()]
    dest=base/'receipts'
    dest.mkdir(exist_ok=True)
    def current():
        rows=[json.loads(p.read_bytes()) for p in sorted(dest.glob('*.json'))]
        return accounting(bound,rows,binding,primes)
    pending=current()
    if stop is not None:
        assert 1<=stop<=bound['packets']
        pending=[i for i in pending if i<stop]
    if not pending:
        print('Requested groups already verified',flush=True)
        return
    assert 1<=workers<=16
    assert shutil.disk_usage(base).free>=1<<30
    if platform.system()=='Linux':
        free=int(next(line.split()[1] for line in Path('/proc/meminfo').read_text().splitlines()
                      if line.startswith('MemAvailable:')))*1024
        assert free>(workers*192+1024)*1024**2
    with TemporaryDirectory(dir=base) as tmp:
        exe=Path(tmp).resolve()/'verify'
        prefix=local_prefix
        flags=[] if not prefix else ['-I'+prefix+'/include','-L'+prefix+'/lib','-Wl,-rpath,'+prefix+'/lib']
        subprocess.run(['cc','-O3','-std=c11','-Wall','-Wextra',*flags,str(base/'cubic196.c'),
                        '-lflint','-lgmp','-o',str(exe)],check=True)
        print('PID',os.getpid(),'workers',workers,'groups',len(pending),'release',binding,
              'executable',digest(exe),flush=True)
        def packet(i):
            start=time.monotonic()
            lo=i*bound['packet']
            part=primes[lo:lo+bound['packet']]
            with (base/'input.bin').open('rb') as f:
                check=subprocess.run([str(exe),*map(str,part)],stdin=f,stdout=subprocess.PIPE,check=True)
            record=receipt(i,binding,part)
            assert check.stdout==''.join(f'{p}\n' for p in part).encode()
            atomic(dest/f'{i:04d}.json',record)
            return i,round(time.monotonic()-start,2)
        queue=iter(pending)
        started=time.monotonic()
        with ThreadPoolExecutor(max_workers=workers) as pool:
            active={pool.submit(packet,i) for i in [next(queue) for _ in range(min(workers,len(pending)))]}
            while active:
                done,active=wait(active,return_when=FIRST_COMPLETED)
                for task in done:
                    i,elapsed=task.result()
                    print(time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'group',i,
                          'seconds',elapsed,'total',round(time.monotonic()-started,2),flush=True)
                for _ in done:
                    j=next(queue,None)
                    if j is not None:
                        active.add(pool.submit(packet,j))
        todo=current()
        assert not todo or (stop is not None and todo[0]>=stop)
        print('Remaining groups',len(todo),flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--base',type=Path,default=Path('.'))
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--stop',type=int)
    parser.add_argument('--prefix')
    args=parser.parse_args()
    with (args.base/'run.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        run(args.base,args.workers,args.stop,args.prefix)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
