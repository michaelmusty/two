"""D187. Exact arithmetic on the saved 673-adic orbit values (Python 3)."""
from hashlib import sha256
import gzip
import json
from pathlib import Path

from worker187 import N,P,size

PHI = [131,1]+[0]*15+[1]
ONE = [1]+[0]*16
X = [0,1]+[0]*15


def trace(v):
    # Newton sums for x^17+x+131, in the integral power basis.
    return 17*v[0]-16*v[16]


def mul(x,y,m):
    c = [0]*33
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                c[i+j] += a*b
    for i in range(32,16,-1):
        c[i-16] -= c[i]
        c[i-17] -= 131*c[i]
    return [a%m for a in c[:17]]


def power(x,e,m):
    y = ONE
    while e:
        if e&1:
            y = mul(x,y,m)
        e //= 2
        if e:
            x = mul(x,x,m)
    return y


def frobenius(n):
    # Lift x^673 as a root of PHI. The power map alone is only correct mod 673.
    def derivative(x,m):
        d = [17*a%m for a in power(x,16,m)]
        d[0] = (d[0]+1)%m
        return d

    y = power(X,P,P)
    w = power(derivative(y,P),P**17-2,P)
    e,m = 1,P
    while e<n:
        e = min(2*e,n)
        m = P**e
        dw = mul(derivative(y,m),w,m)
        w = mul(w,[2-dw[0]]+[-u for u in dw[1:]],m)
        f = [a+b for a,b in zip(power(y,17,m),y)]
        f[0] += 131
        y = [(a-b)%m for a,b in zip(y,mul(f,w,m))]
    assert [(a+b)%m for a,b in zip(y,power(y,17,m))]==[m-131]+[0]*16
    basis = [ONE]
    for _ in range(16):
        basis.append(mul(basis[-1],y,m))
    cols = list(zip(*basis))

    def apply(v):
        return [sum(a*b for a,b in zip(v,col))%m for col in cols]

    z = X
    for _ in range(17):
        z = apply(z)
    assert z==X and y!=X
    return apply


def label_product(x,y):
    z = 0
    while y:
        if y&1:
            z ^= x
        x <<= 1
        if x&256:
            x ^= 0x1d7
        y >>= 1
    return z


def consecutive(x,k):
    out = [1]
    for _ in range(1,k):
        out.append(label_product(x,out[-1]))
    assert len(set(out))==k and label_product(x,out[-1])==1
    return out


GAMMA = consecutive(156,255)
FROB = consecutive(2,17)


def label(k,i):
    if k==15:
        return [0,GAMMA[i-1]]
    return [GAMMA[k],(i-1)^((i-1)>>1)]


def read_values(path,expected):
    """Reject gaps, duplicate records, label errors and any residue mismatch."""
    values = {}
    with gzip.open(path,"rt") as stream:
        for line in stream:
            k,i,a,b,z = json.loads(line)
            assert 1<=i<=size(k) and [a,b]==label(k,i)
            assert (a,b) not in values
            assert len(z)==17 and all(type(c) is int and 0<=c<P**N for c in z)
            assert [a,b]+[c%P for c in z]==expected["residues"][k][i-1]
            values[a,b]=z
    assert len(values)==3855 and values[1,0]==expected["first"]
    return values


def point_sums(values,n):
    assert len(values)==3855
    m = P**n
    sums = [0]*3
    for v in values.values():
        v = [a%m for a in v]
        sq = mul(v,v,m)
        for i,z in enumerate((v,sq,mul(sq,v,m))):
            sums[i] = (sums[i]+trace(z))%m
    assert sums[0]%P==401
    return sums


def expand(values,n):
    """Pack coefficients with eight guard bits for summing 255 points."""
    f = frobenius(n)
    m = P**n
    width = (m.bit_length()+8+7)//8
    table = [None]*65536
    for (a,b),v in values.items():
        original = [c%m for c in v]
        z = original
        summed = [0]*17
        for t in FROB:
            i = label_product(t,a)+256*label_product(t,b)
            assert i and table[i] is None
            table[i] = int.from_bytes(b"".join(c.to_bytes(width,"little") for c in z),"little")
            summed = [u+w for u,w in zip(summed,z)]
            z = f(z)
        assert z==original and [u%m for u in summed]==[trace(original)%m]+[0]*16
    assert table.count(None)==1
    return table,width


def line_sums(table,width,n,u,v):
    """Two fixed axes and one line in each of 15 free Frobenius orbits."""
    m = P**n

    def unpack(w):
        row = w.to_bytes(17*width,"little")
        return [int.from_bytes(row[i:i+width],"little")%m for i in range(0,len(row),width)]

    def axis(slope):
        if slope==256:
            return [256*c for c in GAMMA]
        return [c+256*label_product(slope,c) for c in GAMMA]

    x,y = axis(u),axis(v)
    fixed = [unpack(sum(table[i] for i in row)) for row in (x,y)]
    assert all(not any(z[1:]) for z in fixed)
    free = [unpack(sum(table[a^y[(16*j+s)%255]] for j,a in enumerate(x))) for s in range(15)]
    sums = [0]*3
    for j,w in enumerate(fixed+free):
        sq = mul(w,w,m)
        for i,z in enumerate((w,sq,mul(sq,w,m))):
            sums[i] = (sums[i]+(z[0] if j<2 else trace(z)))%m
    return sums


def moments(values,table186,n,points):
    table,width = expand(values,n)
    result = []
    for u,v,a,b,_ in table186["results"]:
        first,m2,m3 = line_sums(table,width,n,u,v)
        assert first==points[0] and (m2%P,m3%P)==(a,b)
        result.append([u,v,m2,m3])
    assert len(result)==136 and len({tuple(r[:2]) for r in result})==136
    assert len({(r[2]%P,r[3]%P) for r in result})==136
    return result


def save_once(path,obj):
    text = json.dumps(obj,indent=2)+"\n"
    if path.exists():
        if path.read_text()!=text:
            raise ValueError(f"{path} differs from recomputation")
    else:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(text)
        tmp.replace(path)


def compute(data,expected,table186,out,n=N):
    assert 1<=n<=N
    values = read_values(data,expected)
    points = point_sums(values,n)
    report = {"precision":n,"records":len(values),"sha256":sha256(data.read_bytes()).hexdigest(),
              "point_sums":points}
    save_once(out/"points.json",report)
    print("Validated 3,855 records. First trace modulo 673",points[0]%P,flush=True)
    report["lines"] = moments(values,table186,n,points)
    save_once(out/"moments.json",report)
    print("Checked all 136 triples against the first trace and D186 residues.",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    root = Path(__file__).resolve().parent
    compute(root/"values.jsonl.gz",json.loads((root/"expected.json").read_text()),
            json.loads((root/"lines186.json").read_text()),root)
