"""Small helper for review jobs on Chatelet (uses the repository's client; no credentials are printed).
  python3 -B chat.py put LOCAL REMOTE_NAME
  python3 -B chat.py sh 'command'            (run in the review directory)
  python3 -B chat.py bg NAME 'command'       (detached; output in NAME.log, exit code in NAME.rc)
"""
import sys, base64, hashlib, shlex
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'remote_magma'))
import cocalc
DIR = 'two_remote_magma/review_d199'
conf = cocalc.env()

def sh(cmd, timeout=120):
    r = cocalc.rexec(conf, f'mkdir -p {DIR} && cd {DIR} && ' + cmd, timeout=timeout)
    return r

def put(local, name):
    data = Path(local).read_bytes()
    enc = base64.b64encode(data).decode()
    sh(f'rm -f {name}.b64')
    for off in range(0, len(enc), 60000):
        r = sh(f"printf '%s' '{enc[off:off + 60000]}' >> {name}.b64", timeout=300)
        assert r.get('exit_code') == 0, r
    r = sh(f'base64 -d {name}.b64 > {name} && rm -f {name}.b64 && sha256sum {name}', timeout=300)
    assert r['stdout'].split()[0] == hashlib.sha256(data).hexdigest(), r
    print('uploaded', name, len(data), 'bytes')

if __name__ == '__main__':
    if sys.argv[1] == 'put':
        put(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'sh':
        r = sh(sys.argv[2], timeout=int(sys.argv[3]) if len(sys.argv) > 3 else 120)
        print(r.get('stdout', ''), end=''); print(r.get('stderr', ''), end='', file=sys.stderr); print('[exit %s]' % r.get('exit_code'))
    elif sys.argv[1] == 'bg':
        name, cmd = sys.argv[2], sys.argv[3]
        inner = f'({cmd}) > {name}.log 2>&1; echo $? > {name}.rc'
        r = cocalc.rexec(conf, f'mkdir -p {DIR} && cd {DIR} && rm -f {name}.rc && nohup setsid bash -c {shlex.quote(inner)} > /dev/null 2>&1 & echo started', timeout=86400, sock_timeout=20)
        print(r)
