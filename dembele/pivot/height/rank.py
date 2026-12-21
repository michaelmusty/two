"""Screen integral elements by their conjugates. No rounding is used as proof."""
from pathlib import Path
import json
import math
import numpy as np

ROOT = math.sqrt(2.0)


def coordinates(a):
    """Rows are basis elements, two real places of K, then conjugate pairs."""
    n=len(a)//2
    assert n%2==1 and a.shape==(2*n,2*n)
    b=a.reshape(2*n,2,n)
    z=np.empty((len(a),2,(n+1)//2),complex)
    z[:,:,0]=b[:,:,0]
    z[:,:,1:]=(b[:,:,1::2]+1j*b[:,:,2::2])/ROOT
    return z


def t2(z):
    x=np.abs(z)**2
    return (x[...,0]+2*x[...,1:].sum(axis=-1)).sum(axis=-1)


def mahler(z):
    x=np.log2(np.maximum(1,np.abs(z)))
    return (x[...,0]+2*x[...,1:].sum(axis=-1)).sum(axis=-1)


def rank_height(z):
    """Estimate log2 height via values on a circle. Roundoff affects ranking only."""
    n=2*(2*z.shape[-1]-1)
    size=1 << (n+1).bit_length()
    t=np.exp(-2j*np.pi*(np.arange(size//2+1)+0.125)/size)
    # A full circle is used because the phase shift avoids exact real zeros.
    t=np.concatenate((t,np.exp(-2j*np.pi*(np.arange(size//2+1,size)+0.125)/size)))
    u=z[:,1:].ravel()[:,None]
    vals=t*t-2*u.real*t+np.abs(u)**2
    logs=np.log(vals).sum(axis=0)+np.log(t-z[0,0]).astype(complex)+np.log(t-z[1,0])
    h=logs.real.max()
    coeff=np.abs(np.fft.ifft(np.exp(logs-h)))
    assert np.isfinite(h) and np.max(coeff[n+1:])<1e-6
    return float(h/math.log(2)+np.log2(coeff.max()))


def centers(z):
    return (z[...,0].real+2*z[...,1:].real.sum(axis=-1))/(2*z.shape[-1]-1)


def main():
    lines=Path('embeddings.txt').read_text().replace(' E','E').splitlines()
    z=coordinates(np.loadtxt(lines,delimiter=','))
    idx=np.flatnonzero(np.max(abs(z-z[:,:,0:1]),axis=(1,2))>1e-6)
    print('Basis elements outside K',len(idx),'of',len(z),flush=True)
    if len(idx)<2:
        raise ArithmeticError('Insufficient candidates')
    # Keep all singletons. Shortlist sums and differences by Mahler measure
    # and by the sum of squared moduli after centering separately over K.
    paths=[(int(i),None,0) for i in idx]
    pairs=[]
    for pos,i in enumerate(idx[:-1]):
        js=idx[pos+1:]
        for sign in (-1,1):
            q=z[i]+sign*z[js]
            q=q-centers(q)[:,:,None]
            ma,tt=mahler(q),t2(q)
            for j,m,v in zip(js,ma,tt):
                if v>1e-8:
                    pairs.append((float(m),float(v),int(i),int(j),sign))
    for j in (0,1):
        for row in sorted(pairs,key=lambda r:r[j])[:192]:
            if row[2:] not in paths:
                paths.append(row[2:])
    print('Pairs considered',len(pairs),'directions retained',len(paths),flush=True)
    units=1+np.array([ROOT,-ROOT])
    offsets=np.array([(i,j) for i in range(-2,3) for j in range(-2,3)])
    shortlist=[]
    count=0
    for i,j,e in paths:
        w=z[i].copy()
        if j is not None:
            w+=e*z[j]
        for k in range(-3,4):
            v=w*units[None,:].T**k
            # Try neighborhoods of the trace center and each real root.
            mid,real=centers(v),v[:,0].real
            targets=np.array([mid,real,[mid[0],real[1]],[real[0],mid[1]]])
            b0=np.rint(np.column_stack(((targets[:,0]+targets[:,1])/2,
                                       (targets[:,0]-targets[:,1])/(2*ROOT)))).astype(np.int64)
            shifts=np.unique(np.vstack((np.zeros((1,2),dtype=np.int64),
                              (b0[:,None]+offsets[None]).reshape(-1,2))),axis=0)
            q=v[None,:,:]-(shifts[:,0:1]+shifts[:,1:2]*np.array([ROOT,-ROOT]))[:,:,None]
            ma,tt=mahler(q),t2(q)
            count+=len(q)
            for b in np.unique(np.r_[np.argsort(ma)[:3],np.argmin(tt),np.flatnonzero((shifts==0).all(axis=1))]):
                a,c=map(int,shifts[b])
                shortlist.append((float(ma[b]),float(tt[b]),i,j,e,k,a,c))
    def element(row):
        _,_,i,j,e,k,a,b=row
        w=z[i].copy()
        if j is not None:
            w+=e*z[j]
        return w*units[:,None]**k-(a+b*np.array([ROOT,-ROOT]))[:,None]
    def description(row):
        ma,t,i,j,e,k,a,b=row
        return dict(i=i+1,j=0 if j is None else j+1,sign=e,k=k,a=a,b=b,
                    log2_mahler=ma,t2=t,log2_height=rank_height(element(row)))
    # Include all unmodified basis vectors to make a direct comparison.
    plain=[r for r in shortlist if r[3] is None and r[5:]==(0,0,0)]
    assert len(plain)==len(idx)
    best_t2=min(shortlist,key=lambda r:r[1])
    seen=set(plain+[best_t2]+sorted(shortlist,key=lambda r:r[0])[:256])
    ranking=sorted((description(r) for r in sorted(seen,key=str)),key=lambda d:d['log2_height'])
    raw=min((d for d in ranking if not d['j'] and not d['k'] and not d['a'] and not d['b']),
            key=lambda d:d['log2_height'])
    winner=ranking[0]
    info=dict(dimension=len(z),pairs=len(pairs),screened=count,ranked=len(ranking),
              best_unmodified=raw,shortest_screened=description(best_t2),top=ranking[:16])
    Path('ranking.json').write_text(json.dumps(info,indent=2)+'\n')
    for name,data in [('basis',raw),('by T2',info['shortest_screened']),('by height',winner)]:
        print(name,data,flush=True)
    keys=('i','j','sign','k','a','b')
    choices=[]
    for record in [winner,info['shortest_screened'],raw]+ranking[1:9]:
        v=[record[k] for k in keys]
        if v not in choices:
            choices.append(v)
    Path('choices.gp').write_text('choices = '+str(choices)+';\n')
    print('Screened',count,'ranked',len(ranking),flush=True)


if __name__=='__main__':
    main()
