"""D189. Construct the two line trace matrices and recover the local polynomial.

Run with Sage's Python. All dense products are integer products reduced at
the end, including at the prime-power precisions where division is delicate.
"""
import argparse
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from math import prod
from time import monotonic

from sage.all import GF, ZZ, block_matrix, identity_matrix, matrix, vector

from chatelet187 import RESULTS, expected_data
from correlations188 import OUT, SOURCE, trace_row
from trace187 import N, P, FROB, frobenius, label_product, read_values, save_once
from verify188 import groups
from y_lines import line_indices

SLOPES = (132,203)
GROUPS = list(groups(2))
# D186's column ordering, restricted to the 257 pivots for this pair.
QUADRATIC = [j-2 for j in (*range(2,17),19,21,22,24,30)]
CUBIC = list(combinations_with_replacement(range(35),2))[:235]
COLUMNS = [0,1]+[j+2 for j in QUADRATIC]+list(range(37,272))


def stack(blocks):
    return block_matrix([[x] for x in blocks],subdivide=False)


def sample_transforms(m):
    """Evaluate degree <=16 inputs and reduce an interpolated triple product."""
    nodes = range(-24,25)
    cols = []
    for i in nodes:
        a = [1]
        for j in nodes:
            if j!=i:
                a = [u-j*v for u,v in zip([0]+a,a+[0])]
        # Reduce modulo X^17+X+131 before dividing by the nodal derivative.
        for k in range(48,16,-1):
            a[k-16] -= a[k]
            a[k-17] -= 131*a[k]
        w = pow(prod(i-j for j in nodes if j!=i),-1,m)
        cols.append([v*w%m for v in a[:17]])
    V = matrix(ZZ,[[i**k for k in range(17)] for i in nodes])
    T = matrix(ZZ,cols).transpose()
    assert T*V%m==identity_matrix(ZZ,17)
    return V,T


def point_lines(values,n):
    """Map just the required 4335 labels to their Frobenius conjugates."""
    m = P**n
    table = {}
    for (a,b),z in values.items():
        for j,t in enumerate(FROB):
            label = label_product(t,a)+256*label_product(t,b)
            assert label and label not in table
            table[label] = (j,z)
    assert len(table)==65535
    f = frobenius(n)
    I = identity_matrix(ZZ,17)
    F = matrix(ZZ,[f([int(a) for a in row]) for row in I.rows()])
    powers = [I]
    for _ in range(16):
        powers.append(powers[-1]*F%m)
    assert powers[-1]*F%m==I
    for row in line_indices(*SLOPES):
        packets = [[] for _ in FROB]
        for i,mask in enumerate(row):
            k,z = table[int(mask)]
            packets[k].append((i,[a%m for a in z]))
        w = [None]*255
        for k,batch in enumerate(packets):
            if not batch:
                continue
            ids,z = zip(*batch)
            Z = matrix(ZZ,list(z))*powers[k]%m
            for i,v in zip(ids,Z.rows()):
                w[i] = v
        assert None not in w
        yield matrix(ZZ,w)


def features(W,V,T,m):
    """All 257 basis functions for one 255-point line, in 17 coordinates."""
    # h_g(j) is a sum of at most eight cyclic shifts. The first group
    # is {0}, so the first block is W itself.
    offsets = []
    for g in GROUPS:
        total = sum(W.matrix_from_rows(list(range(j,255))+list(range(j))) for j in g)
        offsets.append(total%m)
    H = stack(offsets)
    del offsets
    # Only eight leading indices are needed on the left in the cubic terms.
    assert max(i for i,j in CUBIC)==7
    data = []
    for k in range(0,49,7):
        # Bound peak memory at high precision by processing seven nodes at once.
        for row in (V[k:k+7]*H.transpose()%m).rows():
            h = matrix(ZZ,35,255,row.list())
            w = h[0]
            wh = matrix(ZZ,8,255,[w[j]*row[i*255+j]%m for i in range(8) for j in range(255)])
            obs = wh.stack(matrix(w))*h.transpose()%m
            data.append([obs[8,g] for g in QUADRATIC]+[obs[i,j] for i,j in CUBIC])
    higher = T*matrix(ZZ,data)%m
    one = vector(ZZ,[1]+[0]*16)
    s = sum(W.rows())%m
    return matrix(ZZ,[one,s]).transpose().augment(higher)


def traces(blocks,m):
    """Use a trace block for each free orbit, and count a fixed line once."""
    gram = matrix(ZZ,[trace_row(z) for z in identity_matrix(ZZ,17).rows()])
    E,TE,TAE = [],[],[]
    for j,R in enumerate(blocks):
        assert R.dimensions()==(17,257)
        a = R.column(1)
        if j<2:
            assert not R[1:]
            e = R[:1]
            E.append(e)
            TE.append(e)
            TAE.append(a[0]*e%m)
        else:
            # T(a)[r,s] = Tr(a*X^(r+s)), extended by X^17=-X-131.
            row = trace_row(a)
            for _ in range(16):
                row.append(-row[-16]-131*row[-17])
            Ta = matrix(ZZ,[row[k:k+17] for k in range(17)])
            E.append(R)
            TE.append(gram*R%m)
            TAE.append(Ta*R%m)
        print("Trace block",j+1,"of 17",flush=True)
    E = stack(E)
    assert E.dimensions()==(257,257) and E.change_ring(GF(P)).rank()==257
    B = E.transpose()*stack(TE)%m
    C = E.transpose()*stack(TAE)%m
    assert B.is_symmetric() and C.is_symmetric() and C[0]==B[1] and B[0,0]==257
    return B,C


def inverse(A,n):
    """Lift an inverse from F_p. The final step only has one large operand."""
    I = identity_matrix(ZZ,A.nrows())
    X = A.change_ring(GF(P)).inverse().change_ring(ZZ)
    schedule = [n]
    while schedule[-1]>1:
        schedule.append((schedule[-1]+1)//2)
    for k in reversed(schedule[:-1]):
        q = P**k
        X = X*((2*I-(A%q)*X)%q)%q
    return X


def recover(B,C,n):
    """Krylov relation in B^-1 C, using only the matrix pair as input."""
    m = P**n
    F = inverse(B,n)*C%m
    assert B*F%m==C
    x = vector(ZZ,[1]+[0]*256)
    cols = [x]
    for _ in range(257):
        x = F*x%m
        cols.append(x)
    K = matrix(ZZ,cols[:-1]).transpose()
    # The linear function separates the 257 lines mod p. Thus e0 is cyclic
    # for this choice of basis and K is invertible at every precision.
    z = inverse(K,n)*(-x)%m
    assert (K*z+x)%m==0
    return list(map(int,z))+[1]


def digest(A,m):
    h = sha256()
    width = ((m-1).bit_length()+7)//8
    for i in range(257):
        for x in A[i][i:]:
            h.update(int(x).to_bytes(width,"little"))
    return h.hexdigest()


def run(n):
    start = monotonic()
    m = P**n
    path = SOURCE/"values.jsonl.gz"
    values = read_values(path,expected_data())
    V,T = sample_transforms(m)
    B,C = traces((features(W,V,T,m) for W in point_lines(values,n)),m)
    print("Built both matrices in",round(monotonic()-start,2),"seconds",flush=True)
    coeff = recover(B,C,n)
    # External comparison only after the Krylov computation.
    saved = json.loads((OUT/"local257.json").read_text())
    assert saved["sha256"]==sha256(path.read_bytes()).hexdigest()
    assert saved["slopes"]==list(SLOPES) and saved["coefficient_order"]=="constant first"
    assert coeff==[x%m for x in saved["coefficients"]]
    offsets = json.loads((OUT/"offsets.json").read_text())["values"]
    assert list(B[0][2:22])==[sum(offsets[t] for t in GROUPS[g])%m for g in QUADRATIC]
    data = json.loads((SOURCE/"moments.json").read_text())
    L1 = data["point_sums"][0]
    L2,L3 = next((x,y) for u,v,x,y in data["lines"] if (u,v)==SLOPES)
    assert (B[0,1],B[1,1],C[1,1])==(L1%m,L2%m,L3%m)
    print("All 258 coefficients match modulo 673^"+str(n),"in",round(monotonic()-start,2),"seconds")
    info = dict(sha256=saved["sha256"],precision=n,slopes=list(SLOPES),columns=COLUMNS,
                upper_triangle_sha256=[digest(A,m) for A in (B,C)],
                coefficients_sha256=sha256(json.dumps(coeff,separators=(",",":")).encode()).hexdigest())
    return info


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("n",type=int,choices=range(1,N+1),metavar="N")
    ap.add_argument("--save",action="store_true")
    args = ap.parse_args()
    info = run(args.n)
    if args.save:
        save_once(RESULTS/"theta_d189"/f"matrices_{args.n}.json",info)
