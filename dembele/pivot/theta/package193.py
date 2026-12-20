"""Prepare a deterministic, self-contained D193 verification bundle."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

THETA=Path(__file__).resolve().parent
ROOT=THETA.parents[2]
RESULTS=THETA.parent/'results'
D193=RESULTS/'theta_d193'
BUNDLE=D193/'cache'/'field193.zip'

RUN="""#!/bin/sh
set -eu
cd "$(dirname "$0")/dembele/pivot/theta"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for script in norm193 frobenius193 discriminant193 verify193 dyadic193 eisenstein193
do
    echo "Checking $script"
    sage -python -B -u "$script.py"
done
sage -python -B -m unittest -v test_193
"""

GUIDE="""# An explicit nonsolvable extension ramified only at 2

[Read the proof](dembele/certificates/field-d193.md). The
[degree-514 polynomial](dembele/pivot/results/theta_d193/polynomial514.json)
is given in ascending order using signed hexadecimal integers. The proof
starts with the [degree-257 polynomial](dembele/pivot/results/theta_d191/polynomial257.json)
over Q(sqrt 2). The identification with Dembélé's field remains open.

Use a 64-bit installation of SageMath with gmpy2 and NumPy, a C compiler,
and FLINT and GMP development files under Sage's local prefix. The reference
run used SageMath 10.6 on macOS. Allow 1 GiB free for temporary files.
From this directory run

```sh
sh verify.sh
```

All computations are local. The scripts compare regenerated results with
the enclosed files. They create an intermediate cache under
`dembele/pivot/results/theta_d193/cache/`. To repeat the independent
determinant check alone after the first run, go to `dembele/pivot/theta`
and run `sage -python -B verify193.py`. Neither the original lift archives
nor access to Chatelet is needed.

To load the integral polynomial from this directory in Sage Python use

```python
import json
from pathlib import Path
from sage.all import ZZ, PolynomialRing

p = Path("dembele/pivot/results/theta_d193/polynomial514.json")
rows = json.loads(p.read_bytes())["coefficients"]
H = PolynomialRing(ZZ, "X")([ZZ(int(x,16)) for x in rows])
assert H.is_monic() and H.degree() == 514
```

The two archived survey files are inputs to the Frobenius comparisons.
The geometric reconstruction and the separate D194 experiments are
outside this bundle. SHA256SUMS covers every other file.
"""


def contents(*,combined=False):
    files=[ROOT/'LICENSE',RESULTS/'theta_d191/polynomial257.json',
           RESULTS/'frobenius_order_scan_raw.txt',ROOT/'dembele/data/computed/constituents.json']
    files.extend(D193/(n+'.json') for n in
                 ('norm','polynomial514','discriminant','independent','dyadic','eisenstein','frobenius'))
    files.extend(THETA/(n+'.py') for n in
                 ('discriminant193','verify193','frobenius193','norm193','dyadic193',
                  'eisenstein193','trace187','worker187','test_193'))
    files.extend(THETA/n for n in ('verify193.c','subresultants193.c'))
    out={str(p.relative_to(ROOT)):p.read_bytes() for p in files}
    note=ROOT/'dembele/certificates/field-d193.md'
    text=note.read_text().replace('[theta directory](../pivot/theta/README.md#d193-and-d194)',
                                  '[bundle guide](../../README.md)')
    text=text.replace('[separate PARI check](production-d191.md#nonsolvability-of-the-saved-polynomial)',
                      'separate PARI check in the repository D191 note')
    if not combined:
        text=text.replace('[cross-ratio experiment](cross-ratios-d194.md)',
                          'cross-ratio experiment in the repository D194 note')
        text=text.replace('[cubic identity](group-d196.md)', 'cubic identity in the repository D196 note')
        text=text.replace('[local calculation](local-d197.md)', 'local calculation in the repository D197 note')
    out[str(note.relative_to(ROOT))]=text.encode()
    out['README.md']=GUIDE.encode()
    out['verify.sh']=RUN.encode()
    out['SHA256SUMS']=''.join(f'{sha256(out[n]).hexdigest()}  {n}\n' for n in sorted(out)).encode()
    return out


def main():
    BUNDLE.parent.mkdir(parents=True,exist_ok=True)
    fields=contents()
    tmp=BUNDLE.with_suffix('.part')
    with ZipFile(tmp,'w') as z:
        for name in sorted(fields):
            info=ZipInfo('field193/'+name,(2026,12,20,0,0,0))
            info.external_attr=0o100644<<16
            z.writestr(info,fields[name],compress_type=ZIP_DEFLATED)
    with ZipFile(tmp) as z:
        assert len(z.namelist())==len(fields) and z.testzip() is None
        for name,data in fields.items():
            assert z.read('field193/'+name)==data
    tmp.replace(BUNDLE)
    print(sha256(BUNDLE.read_bytes()).hexdigest(),BUNDLE)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
