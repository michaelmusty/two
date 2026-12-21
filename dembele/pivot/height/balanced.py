"""Find the T2-minimizing affine generator and shorter encodings on Chatelet."""
from pathlib import Path
import argparse
import json
from gmpy2 import mpz,mpfr,get_context,rint,sqrt
import numpy as np
from scipy.optimize import minimize
from affine import input_file,N,S,make,rational_poly


def center_search(z):
    # Sum of the partial log-products of the j largest root moduli.
    # This is a score for choosing shifts. Final comparisons use integers.
    def score(x):
        a=np.sort(np.log2(np.maximum(abs(z-np.asarray(x)[:,None]),1e-30)).ravel())
        return a.dot(np.arange(1,len(a)+1))
    q=min((minimize(score,x,method='Nelder-Mead',options={'maxiter':500})
           for x in [[0,0],[40,28],[50,55],z.real.mean(axis=1)]),key=lambda q:q.fun)
    return tuple(q.x)


def run(args):
    f=input_file(args.input)
    old=rational_poly(f)
    print('original',max(abs(t).bit_length() for t in old),sum(abs(t).bit_length() for t in old))
    a,b=((-x+N//2)//N for x in f[-2])
    print('T2 centered relative trace',-f[-2][0]-N*a,-f[-2][1]-N*b)
    if args.using:
        q=json.loads(args.using.read_bytes())
        assert q['k']==0 and (int(q['a']),int(q['b']))==(a,b)
        return
    Z=[]
    for k in (1,2):
        rows=[tuple(map(int,r.split())) for r in (args.centers/f'centers{k}.txt').read_text().splitlines()]
        z=np.array([complex(x,y)/2.**120 for x,y in rows])
        Z.append(np.r_[z,z[1:].conjugate()])
    centers=center_search(np.array(Z))
    print('numerical choice of normalized shifts',centers)
    r=sqrt(mpfr(2))
    real=mpfr((args.centers/'real2.txt').read_text().strip())
    choices=[('t2',a,b)]
    for name,x,y in [('balanced',*centers),('real',40,real),('middle',40,29)]:
        x=mpfr(float(x))*S
        y=(mpfr(float(y)) if name!='real' else real)*S
        choices.append((name,mpz(rint((x+y)/2)),mpz(rint((x-y)/(2*r)))))
    for name,a,b in choices:
        print('Candidate',name,flush=True)
        make(f,0,a,b,Path(name+'.json'))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path)
    ap.add_argument('--centers',type=Path,default=Path('.'))
    ap.add_argument('--using',type=Path)
    get_context().precision=2450
    run(ap.parse_args())
