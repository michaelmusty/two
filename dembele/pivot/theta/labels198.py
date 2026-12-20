"""Match all off-diagonal cubic entries at 673 with the projective coloring."""
from hashlib import sha256
import json
import numpy as np

from audit196 import DEST as D196,rows
from check195 import coordinates,sym
from binary194 import REPS,MUL,INV,INF,detexp
from discriminant193 import DIGEST,integral
from trace187 import P,FROB,frobenius,ONE,save_once

OUT=D196.parent/'theta_d188'
DEST=D196.parent/'theta_d198'
Z=255


def product(a,b):
    """Products in F_673[x]/(x^17+x+131), vectorized over all leading axes."""
    a,b=np.broadcast_arrays(a,b)
    assert a.shape[-1]==17
    c=np.zeros(a.shape[:-1]+(33,),dtype=np.int64)
    for i in range(17):
        c[...,i:i+17]+=a[...,i,None]*b
    for i in reversed(range(17,33)):
        c[...,i-16]-=c[...,i]
        c[...,i-17]-=131*c[...,i]
    return c[...,:17]%P


def label_table():
    source=(OUT/'local257.json').read_bytes()
    data=json.loads(source)
    scale=integral()[0]
    assert data['slopes']==[132,203] and len(data['root_representatives'])==17
    roots=np.zeros((257,17),dtype=np.int64)
    step=frobenius(1)
    sigma={}
    for i,a in zip(REPS,data['root_representatives']):
        r=[x*scale%P for x in a]
        for t in FROB if i not in (0,INF) else [1]:
            j=INF if i==INF else MUL[i][INV[MUL[t][t]]]
            roots[j,:]=r
            r=step(r)
            sigma[j]=INF if j==INF else MUL[j][INV[MUL[2][2]]]
        assert np.array_equal(roots[i],r)
    assert len(set(map(tuple,roots)))==len(sigma)==257
    return roots,[sigma[i] for i in range(257)],sha256(source).hexdigest()


def table(f,Q,roots,sigma):
    """Evaluate Q on orbit representatives first. Extend each entire row by Frobenius."""
    V=np.empty((257,257,17),dtype=np.int64)
    V[:,0,:]=ONE
    for j in range(1,257):
        V[:,j,:]=product(V[:,j-1,:],roots)
    assert not np.any((product(V[:,-1,:],roots)+(f[:-1].astype(np.int64)@V))%P)
    step=frobenius(1)
    S=np.array([step(r.tolist()) for r in np.eye(17,dtype=np.int64)],dtype=np.int64)
    assert np.array_equal(roots@S%P,roots[sigma])
    U=V.transpose(1,0,2).reshape(257,-1).astype(float)
    assert 257*P*P<2**53
    A=np.empty_like(V)
    for j in REPS:
        e=(V[j].T@Q%P)@U%P
        y=e.reshape(17,257,17).astype(np.int64)
        c=np.zeros((257,33),dtype=np.int64)
        for k in range(17):
            c[:,k:k+17]+=y[k]
        for k in reversed(range(17,33)):
            c[:,k-16]-=c[:,k]
            c[:,k-17]-=131*c[:,k]
        A[j]=c[:,:17]%P
        h=j
        while sigma[h]!=j:
            A[sigma[h],sigma]=A[h]@S%P
            h=sigma[h]
        assert np.array_equal(A[j,sigma],A[h]@S%P)
    assert np.array_equal(A,A.transpose(1,0,2))
    assert np.array_equal(np.any(A!=0,axis=2),~np.eye(257,dtype=bool))
    return A


def check(A):
    # After removing the determinant character, H_ij must be an outer
    # product away from the diagonal. A single pivot suffices.
    scale=np.array([[pow(Z,-detexp(i,j),P) if i!=j else 0 for j in range(257)]
                    for i in range(257)],dtype=np.int64)
    H=A*scale[:,:,None]%P
    i,j=np.triu_indices(256,1)
    i,j=i+1,j+1
    L=product(product(H[i,0],H[j,0]),H[1,2])
    R=product(product(H[1,0],H[2,0]),H[i,j])
    assert np.all(np.any(L,axis=1)) and np.array_equal(L,R)
    return len(i)


def main():
    path=D196/'cache/input.bin'
    h=sha256(path.read_bytes()).hexdigest()
    assert h==json.loads((D196/'audit.json').read_bytes())['input_sha256']
    coeff,B,C,c,t=rows(path)
    f,U=coordinates(P,283,coeff,B+C)
    T=sym([(x+283*y+Z*(a+283*b))%P for x,y,a,b in t])
    Q=(U@T%P)@U.T%P
    roots,sigma,d=label_table()
    A=table(f,Q,roots,sigma)
    count=check(A)
    result=dict(polynomial=DIGEST,proof_data=h,labels=d,prime=P,sqrt2=283,omega=Z,
                off_diagonal=257*256//2,pivot_equalities=count,
                root_sha256=sha256(roots.astype('<u2').tobytes()).hexdigest(),
                table_sha256=sha256(A.astype('<u2').tobytes()).hexdigest())
    print(result)
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'labels.json',result)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
