"""Independent checks for the split-prime determinant, separate from D191 data."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from sage.all import QuadraticField, PolynomialRing

from chatelet191 import DEST
from chatelet187 import RESULTS
from pencil191 import upper, exact, monic, check_evaluations, check_local
from trace187 import P, save_once
from verify188 import generator


def control17(cache):
    data = json.loads((RESULTS/"harbater_moments_d186.json").read_text())
    pairs = [(data["matrices"][s][i][j],0) for s,i,j in upper(17)]
    det,info = exact(17,pairs,cache)
    check_evaluations(det,pairs)
    assert monic(det,1)==[(x,0,1) for x in data["coefficients_low_to_high"]]
    assert exact(17,pairs,cache)==(det,info)
    print("D186 control and CRT restart passed.",flush=True)
    return info


def control257(cache):
    # With E=I+J (J all ones), use E^t E and E^t diag(3*u_i) E.
    # The characteristic polynomial after undoing the scale has roots u_i.
    n,scale = 257,3
    roots = [(i-102,i%11-5) for i in range(n)]
    a,b = map(sum,zip(*roots))
    pairs = []
    for s,i,j in upper(n):
        if s==0:
            pairs.append((n+2+int(i==j),0))
        else:
            u,v = roots[i]
            w,z = roots[j]
            pairs.append((scale*(a+u+w+(i==j)*u),scale*(b+v+z+(i==j)*v)))
    det,info = exact(n,pairs,cache)
    assert det[-1]==((n+1)**2,0)
    check_evaluations(det,pairs)
    K = QuadraticField(2,"r")
    r = K.gen()
    x = PolynomialRing(K,"x").gen()
    f = x.parent().one()
    for u,v in roots:
        f *= x-(u+v*r)
    recovered = monic(det,scale)
    assert [(int(u)+int(v)*r)/int(d) for u,v,d in recovered]==f.list()
    root = generator(512)[2]
    modulus = P**512
    local = [(int(t[0])+int(t[1])*root)%modulus for t in f.list()]
    check_local(det,local,scale,512)
    print("All 258 synthetic quadratic coefficients and the scaling passed.",flush=True)
    return info


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    with TemporaryDirectory() as tmp:
        save_once(DEST/"controls.json",dict(harbater17=control17(Path(tmp)),
                                           constructed257=control257(Path(tmp))))
