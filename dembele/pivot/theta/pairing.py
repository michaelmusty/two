"""Read the two generators' Weil pairings and enumerate isotropic lines."""
from ast import literal_eval
from hashlib import sha256
from itertools import combinations

from build import ROOT, build_y


def mul(x,y):
    """Mask arithmetic of script 12 in F' = F2[t]/(t^8+t^7+t^6+t^4+t^2+t+1)."""
    c = 0
    while y:
        if y&1:
            c ^= x
        y >>= 1
        x <<= 1
        if x&256:
            x ^= 0x1d7
    return c


def powers(x,n):
    z = [1]
    for _ in range(n-1):
        z.append(mul(z[-1],x))
    assert mul(z[-1],x)==1 and len(set(z))==n
    return z


def rank2(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def vector(a,b):
    return a+256*b


def times(c,v):
    return vector(mul(c,v&255),mul(c,v>>8))


def gram():
    log = (ROOT / "results/weil_pairing673_d186.txt").read_text()
    assert log.startswith("INPUT "+sha256(build_y(False,pairing=True)).hexdigest()+"\n")
    assert log.rstrip().endswith("DONE|53_Y_PAIRING")
    signs = {}
    for row in log.splitlines():
        if row.startswith("PAIR|"):
            _,name,s = row.split("|")
            z = literal_eval(s)
            assert len(z)==17 and set(z)=={0,1}
            signs[name] = z
    signs["yx"] = [signs["xy"][-i] for i in range(17)]
    def entry(i,j):
        name = "xy"[i//8]+"xy"[j//8]
        return signs[name][(j%8-i%8)%17]
    assert all(not entry(i,i) and entry(i,j)==entry(j,i)
               for i in range(16) for j in range(16))
    rows = [sum(entry(i,j)<<j for j in range(16)) for i in range(16)]
    assert rank2(rows)==16

    def pair(x,y):
        return sum((row&y).bit_count() for i,row in enumerate(rows) if x>>i&1)%2

    # The 17 measured shifts give redundant constraints on the 8+8 basis.
    for name,z in signs.items():
        a,b = [1 if c=="x" else 256 for c in name]
        orbit = powers(2,17)
        assert all(pair(times(x,a),times(y,b))==z[(j-i)%17]
                   for i,x in enumerate(orbit) for j,y in enumerate(orbit))
    return pair


def isotropic():
    pair = gram()
    lines = []
    for m in range(257):
        v = vector(1,m) if m < 256 else vector(0,1)
        basis = [times(1<<i,v) for i in range(8)]
        if all(not pair(x,y) for x,y in combinations(basis,2)):
            lines.append(m)
    assert len(lines)==17
    return lines


if __name__=="__main__":
    print("Weil pairing rank 16. Isotropic slopes in script 12 coordinates",isotropic())
    print("Unordered pairs",len(list(combinations(isotropic(),2))))
