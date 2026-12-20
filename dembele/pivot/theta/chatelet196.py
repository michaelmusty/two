"""Immutable staging, restart, and off-host receipt checks for D196."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import base64
import json
import sys
import time

import chatelet187 as host

ROOT=Path(__file__).resolve().parent
DEST=host.RESULTS/'theta_d196'
REMOTE='two_remote_magma/pivot_lift/theta_d196'
host.REMOTE=REMOTE


def stage_data():
    info=json.loads((DEST/'bound.json').read_bytes())
    path=DEST/'cache/input.bin'
    digest=info['data_sha256']
    data=path.read_bytes()
    assert sha256(data).hexdigest()==digest
    result=host.rexec(host.env(),'mkdir -p '+REMOTE+'/upload')
    assert result.get('exit_code')==0
    prior=host.remote('if test -e input.bin; then sha256sum input.bin; fi')
    if prior:
        assert prior.split()[0]==digest
        print('Checked',prior.strip())
        return
    width=45000
    directory='upload/'+digest
    done=set(host.remote(f'mkdir -p {directory} && ls -1 {directory}').splitlines())
    def part(offset):
        name=f'p{offset//width:05d}'
        if name in done:
            return
        chunk=data[offset:offset+width]
        encoded=base64.b64encode(chunk).decode('ascii')
        current=sha256(chunk).hexdigest()
        cmd=(f'set -e; cd {directory}; t=$(mktemp partial.XXXXXXXX); '
             f"printf '%s' '{encoded}' | base64 -d > \"$t\"; "
             f'test "$(sha256sum "$t" | cut -d" " -f1)" = {current}; '
             f'mv "$t" {name}')
        for attempt in range(5):
            try:
                host.remote(cmd)
                return
            except Exception:
                if attempt==4:
                    raise RuntimeError('Could not stage '+name) from None
                time.sleep(3*2**attempt)
    offsets=range(0,len(data),width)
    start=time.monotonic()
    with ThreadPoolExecutor(max_workers=4) as pool:
        for k,_ in enumerate(pool.map(part,offsets),1):
            if k==1 or k%100==0 or k==len(offsets):
                print(k,'of',len(offsets),'chunks',round(time.monotonic()-start,1),flush=True)
    receipt=host.remote(f'set -e; t=$(mktemp upload/data.XXXXXXXX); '
        f'cat {directory}/p????? > "$t"; test "$(sha256sum "$t" | cut -d" " -f1)" = {digest}; '
        'ln "$t" input.bin; unlink "$t"; sha256sum input.bin')
    assert receipt.split()[0]==digest
    print('Checked',receipt.strip())


from run196 import accounting,atomic,digest
import gzip
import os
import shlex

CACHE=DEST/'cache'
ITEMS={'bound.json':DEST/'bound.json','primes.txt':DEST/'primes.txt',
       'cubic196.c':ROOT/'cubic196.c','run196.py':ROOT/'run196.py'}


def local():
    release={n:digest(p) for n,p in ITEMS.items()}
    release['input.bin']=digest(CACHE/'input.bin')
    assert release['input.bin']==json.loads((DEST/'bound.json').read_bytes())['data_sha256']
    atomic(DEST/'release.json',release)
    for name,path in {**ITEMS,'release.json':DEST/'release.json'}.items():
        target=CACHE/name
        if not target.exists():
            target.write_bytes(path.read_bytes())
        assert digest(target)==digest(path)
    return digest(DEST/'release.json')


def stage():
    binding=local()
    host.stage({n:p.read_bytes() for n,p in {**ITEMS,'release.json':DEST/'release.json'}.items()})
    print('Run data staged',binding)


def launch(trial):
    release=local()
    result=host.remote('sha256sum release.json input.bin')
    assert [s.split()[0] for s in result.splitlines()]==[release,digest(CACHE/'input.bin')]
    code=['run196.py','--workers',('2' if trial else '16'),'--prefix','/usr/local']
    if trial:
        code+=['--stop','2']
    log='proof_'+time.strftime('%Y%m%d_%H%M%S',time.gmtime())+'.log'
    print('Log',log,flush=True)
    cmd=('set -C; ulimit -c 0; exec 3> '+log+' || exit 1; '
         '(nohup nice -n 5 python3 -B -u '+shlex.join(code)+' >&3 2>&1 </dev/null & echo $!)')
    print(host.remote(cmd,detach=True),flush=True)


def mirror():
    binding=digest(DEST/'release.json')
    cmd="""python3 -B - <<'PREND'
from pathlib import Path
import base64,gzip,json
from hashlib import sha256
r=Path('release.json').read_bytes()
rows=[json.loads(p.read_bytes()) for p in sorted(Path('receipts').glob('*.json'))]
print(sha256(r).hexdigest())
print(base64.b64encode(gzip.compress(json.dumps(rows).encode())).decode())
PREND"""
    key,data=host.remote(cmd).splitlines()
    assert key==binding
    rows=json.loads(gzip.decompress(base64.b64decode(data,validate=True)))
    bound=json.loads((DEST/'bound.json').read_bytes())
    primes=list(map(int,(DEST/'primes.txt').read_text().split()))
    missing=accounting(bound,rows,binding,primes)
    directory=CACHE/'remote'
    directory.mkdir(exist_ok=True)
    for row in rows:
        atomic(directory/('%04d.json'%row['group']),row)
    allrows=[json.loads(p.read_bytes()) for p in sorted(directory.glob('*.json'))]
    todo=accounting(bound,allrows,binding,primes)
    print(time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),len(rows),'on host,',
          len(allrows),'locally,',len(allrows)*bound['packet'],'verified of',len(primes),flush=True)
    if not todo:
        atomic(DEST/'verified.json',dict(release=binding,bound_bits=bound['bound_bits'],
            product_exceeds_power_of_two=60*len(primes),primes=len(primes),embeddings=4*len(primes),
            packets=allrows))
    return len(todo)


def watch():
    while True:
        try:
            if not mirror():
                return
        except (OSError,RuntimeError) as exc:
            print('Retrying after',type(exc).__name__,flush=True)
        time.sleep(60)


def status():
    print(host.remote('uptime; free -h; ls -t proof_*.log | head -n 1 | xargs -r tail -n 4; '
          'ps -o pid,etime,rss,args -C python3 | grep "run196.py" | head; true'))
    mirror()


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    commands=dict(data=stage_data,stage=stage,local=local,trial=lambda:launch(True),
                  launch=lambda:launch(False),mirror=mirror,watch=watch,status=status)
    if len(sys.argv)!=2 or sys.argv[1] not in commands:
        raise SystemExit('use '+' or '.join(commands))
    commands[sys.argv[1]]()
