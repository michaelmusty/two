"""Build an offline verification bundle. No remote client, lift archive or credentials."""
from hashlib import sha256
import json
import re
from zipfile import ZIP_DEFLATED,ZipFile,ZipInfo

from package193 import ROOT,THETA,RESULTS,contents as original
from run196 import accounting,digest

D196=RESULTS/'theta_d196'
BUNDLE=D196/'cache/field-proof.zip'

SCRIPT="""#!/bin/sh
set -eu
cd "$(dirname "$0")/dembele/pivot/theta"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
case "${1:-full}" in
    full) range= ;;
    quick) range="--stop 2" ;;
    *) echo 'use full or quick' >&2; exit 2 ;;
esac
for script in norm193 frobenius193 dyadic193 eisenstein193 signature197 audit196 labels198 traces198 compare199
do
    echo "Checking $script"
    sage -python -B -u "$script.py"
done
sage -python -B -u check195.py --proof-input
sage -python -B -u direct196.py
sage -python -B -m unittest -v test_193 test_196 test_197 test_198 test_199
if [ -z "$range" ]; then
    sage -python -B -u discriminant193.py
    sage -python -B -u verify193.py
fi
prefix=$(sage -python -B -c 'from sage.env import SAGE_LOCAL; print(SAGE_LOCAL)')
sage -python -B -u run196.py --base ../results/theta_d196/cache --prefix "$prefix" --workers "${WORKERS:-2}" $range
"""

GUIDE="""# Verifying the degree-514 polynomial

Read the [field proof](dembele/certificates/field-d193.md), the
[group test](dembele/certificates/group-d196.md), the
[local calculation](dembele/certificates/local-d197.md), the
[trace comparison](dembele/certificates/labels-d198.md) and the
[identification problem](dembele/certificates/identification-d199.md)
in that order. The identification with Dembélé's field remains open.

The [integer polynomial](dembele/pivot/results/theta_d193/polynomial514.json)
uses signed hexadecimal strings, constant coefficient first. Its
[degree-257 factor](dembele/pivot/results/theta_d191/polynomial257.json)
over Q(sqrt 2) is stored before the rescaling of D193. To load the norm
polynomial from this directory in Sage Python use

```python
from pathlib import Path
from sage.all import PolynomialRing, ZZ
import json

p = Path("dembele/pivot/results/theta_d193/polynomial514.json")
a = json.loads(p.read_bytes())["coefficients"]
H = PolynomialRing(ZZ,"X")([ZZ(int(c,16)) for c in a])
assert H.degree() == 514 and H.is_monic()
```

## Replaying the computation

Use 64-bit little-endian Linux or macOS, SageMath with NumPy and gmpy2,
a C compiler and FLINT and GMP development files under Sage's local
prefix. Allow 1 GiB of free disk space plus normal system overhead.
The field calculation was checked with SageMath 10.6 on macOS. The
group worker also ran under Linux with FLINT 3.1.3. All commands
work offline. Files in SHA256SUMS can be checked with
`shasum -a 256 -c SHA256SUMS`.

For a short check run

```sh
sh verify.sh quick
```

This checks the polynomial, local invariants, witness, bounds, prime
list, traces and tests. It repeats the direct polynomial calculation
at three large primes, exercises the first two group packets and
omits the two large determinant computations. For the complete proof run

```sh
sh verify.sh
```

The full run can take hours. It uses two group workers by default.
Set `WORKERS` to a value from 1 to 16 to change this. Verified packets
are reused on restart. A fresh extraction starts with no completed
packets. The worker code checks the release manifest and prints the
number of remaining groups at the end. Zero remaining is required.

The proof uses explicit matrices as a certificate. Their geometric
origin is immaterial. The original Hecke data and root representatives
are included for comparison. The supporting calculations that found
the polynomial and the matrices are documented in the main repository.
"""


def bundle_data():
    out=original(combined=True)
    for name in ('binary194.py','check195.py','audit196.py','cubic196.c','run196.py','direct196.py','compare199.py',
                 'signature197.py','labels198.py','traces198.py','test_196.py','test_197.py','test_198.py',
                 'test_199.py'):
        path=THETA/name
        out[str(path.relative_to(ROOT))]=path.read_bytes()
    for num,names in [(188,['local257.json']),(194,['matches.json']),(195,['checks.json','pairs.json']),
                      (196,['release.json','primes.txt','bound.json','audit.json','direct.json']),
                      (197,['real.json']),(198,['labels.json','traces.json']),(199,['comparison.json'])]:
        for name in names:
            path=RESULTS/f'theta_d{num}'/name
            out[str(path.relative_to(ROOT))]=path.read_bytes()
    for name in ['release.json','bound.json','primes.txt','input.bin','cubic196.c','run196.py']:
        p=D196/'cache'/name
        out[str(p.relative_to(ROOT))]=p.read_bytes()
    for name in ('cross-ratios-d194.md','character-d195.md','group-d196.md','local-d197.md',
                 'labels-d198.md','identification-d199.md'):
        path=ROOT/'dembele/certificates'/name
        out[str(path.relative_to(ROOT))]=path.read_bytes()
    verified=D196/'verified.json'
    if verified.exists():
        record=json.loads(verified.read_bytes())
        primes=list(map(int,(D196/'primes.txt').read_text().split()))
        binding=digest(D196/'release.json')
        assert record['release']==binding
        assert not accounting(json.loads((D196/'bound.json').read_bytes()),record['packets'],binding,primes)
        out[str(verified.relative_to(ROOT))]=verified.read_bytes()
        log=D196/'run.log'
        if log.exists():
            history=log.read_text()
            assert sorted(map(int,re.findall(r'group (\d+) seconds',history)))==list(range(len(record['packets'])))
            assert history.strip().endswith('Remaining groups 0')
            assert history.count('release '+binding)==2
            out[str(log.relative_to(ROOT))]=log.read_bytes()
    out['verify.sh']=SCRIPT.encode()
    out['README.md']=GUIDE.encode()
    # Keep source citations. Strip links only to discovery notes outside the bundle.
    for name in list(out):
        if name.endswith('.md'):
            def resolve(m):
                target=m[2].split('#')[0]
                if not target or target.startswith('https://'):
                    return m[0]
                path=(ROOT/name).parent/target
                if str(path.resolve().relative_to(ROOT)) in out:
                    return m[0]
                return m[1]+' (main repository)'
            note=out[name].decode().replace('[reproduction instructions](../pivot/theta/README.md#d195-through-d198)',
                                            '[bundle instructions](../../README.md)')
            # Restrict link destinations to paths, leaving TeX coefficients intact.
            out[name]=re.sub(r'\[([^\]]+)\]\(([^)\\\s]+)\)',resolve,note).encode()
    assert br'[X^{256}]\, (h\bmod f)' in out['dembele/certificates/group-d196.md']
    out['SHA256SUMS']=''.join(f'{sha256(out[n]).hexdigest()}  {n}\n' for n in sorted(out)
                              if n!='SHA256SUMS').encode()
    return out


def main():
    out=bundle_data()
    tmp=BUNDLE.with_suffix('.part')
    with ZipFile(tmp,'w') as z:
        for name in sorted(out):
            info=ZipInfo('field-proof/'+name,(2026,12,20,0,0,0))
            info.external_attr=0o100644<<16
            z.writestr(info,out[name],compress_type=ZIP_DEFLATED)
    with ZipFile(tmp) as z:
        assert len(z.namelist())==len(out)
        for name,b in out.items():
            assert z.read('field-proof/'+name)==b
    tmp.replace(BUNDLE)
    print(digest(BUNDLE),BUNDLE)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
