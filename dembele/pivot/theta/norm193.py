"""Make and check the degree-514 norm, a monic polynomial over Z."""
from hashlib import sha256
import json
from sage.all import ZZ, PolynomialRing

from discriminant193 import DEST, DIGEST, integral
from trace187 import save_once


def make():
    scale,h = integral()
    R=PolynomialRing(ZZ,'X')
    a,b=[R([ZZ(int(u)) for u in column]) for column in zip(*h)]
    assert a.degree()==257 and a.is_monic() and b.degree()==256
    f=a*a-2*b*b
    assert f.degree()==514 and f.is_monic()
    output=DEST/'polynomial514.json'
    save_once(output,dict(source=DIGEST,scale=scale,
                          convention='constant first, signed hex integers for the monic norm',
                          coefficients=[hex(int(x)) for x in f]))
    # Re-read the serialized coefficients and check the polynomial identity
    # at 515 distinct integers over Z, with no finite precision arithmetic.
    obj=json.loads(output.read_bytes())
    coeff=[ZZ(int(x,16)) for x in obj['coefficients']]
    assert len(coeff)==515 and coeff[-1]==1
    norm=R(coeff)
    for i in range(-257,258):
        assert norm(i)==a(i)**2-2*b(i)**2
    summary=dict(source=DIGEST,scale=scale,polynomial_sha256=sha256(output.read_bytes()).hexdigest(),
                 degree=514,coefficient_bits=int(max(abs(x).nbits() for x in coeff)),
                 evaluations=[-257,257],nonrational_coefficient_degree=int(b.degree()))
    save_once(DEST/'norm.json',summary)
    print(summary)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    make()
