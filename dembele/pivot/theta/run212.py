"""Optional read-only Magma replay using the D187 inputs on Chatelet."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys

from build import ROOT, build_y

DEST = ROOT/'results/theta_d212'


def source(norm=False):
    code = build_y(False, pairing=True)
    if norm:
        assert code.count(b'function Data(') == 1
        return code.split(b'function Data(')[0]+(ROOT/'theta/norm212.m').read_bytes()
    assert code.count(b'function Pair(') == 1
    return code.split(b'function Pair(')[0]+(ROOT/'theta/tate212.m').read_bytes()


def checksums():
    manifest = json.loads((ROOT/'results/theta_d187/inputs.json').read_text())
    return {key.removeprefix('../prec_213/'): val for key, val in manifest.items()
            if Path(key).name in ['ly_in.m', 'ymodel_in.m', 'exact_lists.m',
                                  'vb_0.txt', 'vb_15.txt']}


def main():
    sys.path.insert(0, str(ROOT.parents[1]))
    from remote_magma.cocalc import env, rexec
    assert sys.argv[1:] in ([], ['--norm'])
    norm = bool(sys.argv[1:])
    code = source(norm)
    data = base64.b64encode(code).decode()
    expected = checksums()
    assert len(expected) == 5
    checks = ''.join(value+'  '+key+'\n' for key, value in sorted(expected.items()))
    cmd = ("cd two_remote_magma/pivot_lift/prec_213 && "
           f"printf '%s' '{checks}' | sha256sum -c - && "
           f"printf '%s' '{data}' | base64 -d | /usr/local/bin/magma -b")
    result = rexec(env(), cmd, timeout=300)
    out = result.get('stdout', '')
    print(out[-1200:])
    if result.get('exit_code') != 0 or 'DONE|212' not in out:
        raise SystemExit('No complete record')
    path = DEST/('norm.log' if norm else 'tate.log')
    log = 'INPUT '+sha256(code).hexdigest()+'\n'+out
    if path.exists():
        def rows(text):
            return [r for r in text.splitlines() if r.startswith(('INPUT ', 'D212|', 'NORM|'))]
        assert rows(path.read_text()) == rows(log)
    else:
        DEST.mkdir(exist_ok=True)
        with path.open('x') as fp:
            fp.write(log)


if __name__ == '__main__':
    main()
