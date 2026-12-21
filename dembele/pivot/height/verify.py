"""Verify a proposed generator and export its polynomial only after proof."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import json
import re
import subprocess
import sys

from affine import D193, input_file, rational_poly

HERE=Path(__file__).resolve().parent


def gp_vector(name,row):
    return name+'=['+','.join(map(str,row))+'];\n'


def dump(path,value):
    tmp=path.with_suffix('.part')
    tmp.write_text(json.dumps(value,indent=2)+'\n')
    tmp.replace(path)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path)
    ap.add_argument('proposal',type=Path,nargs='+')
    ap.add_argument('--gp',type=Path,required=True)
    ap.add_argument('--example',action='store_true')
    args=ap.parse_args()
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    if args.example:
        source='example'
        f=[(-1024,-1024),(512,0),(0,0),(0,0),(0,0),(1,0)]
    else:
        source=D193
        f=input_file(args.input)
    n=len(f)-1
    options=[]
    for path in args.proposal:
        d=json.loads(path.read_bytes())
        u,v,c,h=([int(t) for t in d[k]] for k in ('u','v','psi_u','psi_v'))
        assert len(u)==len(v)==n+1 and len(c)==len(h)==n and u[n]==1 and v[n]==0 and any(v)
        z=rational_poly(list(zip(u,v)))
        assert len(z)==2*n+1 and z[-1]==1
        height=max(abs(x) for x in z)
        bits=sum(abs(x).bit_length() for x in z)
        print('NORM',path.name,'maximum bits',height.bit_length(),'total bits',bits,flush=True)
        options.append((height,bits,str(path),z,(u,v,c,h)))
    if not options:
        raise ValueError('no proposals')
    for height,bits,path,z,rows in sorted(options):
        with TemporaryDirectory(prefix='verify-',dir=Path.cwd()) as folder:
            scratch=Path(folder)
            (scratch/'fAB.gp').write_text(''.join(gp_vector(k,v) for k,v in zip('AB',zip(*f))))
            (scratch/'candidate.gp').write_text(''.join(gp_vector(k,v) for k,v in zip('UVCD',rows)))
            print('Checking',path,flush=True)
            proc=subprocess.Popen([str(args.gp.resolve()),'-q',str(HERE/'check.gp')],
                                   cwd=scratch,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT,text=True)
            outputs=[]
            for line in proc.stdout:
                print(line.rstrip()[:220],flush=True)
                outputs.append(line.strip())
            code=proc.wait()
            if any('nonzero remainder at' in t for t in outputs):
                continue
            if code or any('***' in t and 'Warning:' not in t for t in outputs):
                raise RuntimeError('PARI error, no certificate')
            cert=[t for t in outputs if re.fullmatch(r'CERTIFIED \d+ \d+ \d+',t)]
            if len(cert)!=1:
                raise RuntimeError('missing verification result')
            size,count,bound=map(int,cert[0].split()[1:])
            assert size==n and 61*count>=bound and bound>0
            tag='example' if args.example else 'verified'
            raw=Path(path).read_bytes()
            info=dict(source=source,proposal=Path(path).name,sha256=sha256(raw).hexdigest(),
                      height_bits=height.bit_length(),total_bits=bits,degree=2*n,
                      bound=bound,split_primes=count,coefficients=[hex(x) for x in z])
            dump(Path(tag+'-equation.json'),info)
            Path(tag+'-map.json').write_bytes(raw)
            Path('absolute.gp').write_text(gp_vector('Hcoeff',z))
            print('ACCEPTED',path,info['height_bits'],'bits',flush=True)
            return
    raise ValueError('none of the proposals passed')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
