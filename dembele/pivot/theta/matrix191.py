"""Build D190's two local matrices from a checked D187 or D191 archive."""
from hashlib import sha256
import json

import numpy as np
from sage.all import ZZ, matrix

from archive191 import N, OLD, P, DEST, REDUCTION, SLOPES, load, preliminary
from bounds190 import entries
from moments190 import features, ROOT, traces, recover, digest
from trace187 import save_once


def build(values,n,report):
    m = P**n
    obs = features(values,n)
    rank = json.loads((ROOT/"rank.json").read_text())
    assert rank["columns"]==list(range(257)) and rank["a"]==156
    small = np.array([[(x%P).list() for x in A.columns()] for A in obs],dtype="<u2")
    assert sha256(small.tobytes()).hexdigest()==rank["feature_sha256"]
    assert all(not A[1:] for A in obs[:2])
    sums = obs[0][0]+obs[1][0]+sum(17*A[0]-16*A[16] for A in obs[2:])
    old = json.loads((ROOT/"traces.json").read_text())
    assert list(sums[1:]%REDUCTION)==old["traces"]
    one = matrix(ZZ,17,1,[1]+[0]*16)
    B,C = traces((one.augment(A[:,:256]) for A in obs),m)
    assert list(B[0][1:])==list(sums[:256]%m)
    assert [B[0,1],B[1,1],C[1,1]]==report["line_sums"]
    return B,C


def write_pair(path,pair,n):
    width = ((P**n-1).bit_length()+7)//8
    tmp = path.with_suffix(".part")
    with tmp.open("wb") as f:
        for s,i,j,_ in entries():
            f.write(int(pair[s][i,j]).to_bytes(width,"little"))
    tmp.replace(path)


def read_pair(path,n):
    m = P**n
    width = ((m-1).bit_length()+7)//8
    pair = matrix(ZZ,257,257),matrix(ZZ,257,257)
    with path.open("rb") as f:
        for s,i,j,_ in entries():
            raw = f.read(width)
            x = int.from_bytes(raw,"little")
            assert len(raw)==width and x<m
            pair[s][i,j] = pair[s][j,i] = x
        assert not f.read(1)
    return pair


def checked_pair(values,report,cache):
    n = report["precision"]
    assert n in (N,OLD) and report["slopes"]==list(SLOPES)
    cache.mkdir(parents=True,exist_ok=True)
    path = cache/f"matrices_{n}.bin"
    receipt = cache/f"matrices_{n}.json"
    if receipt.exists():
        info = json.loads(receipt.read_text())
        assert info["sha256"]==report["sha256"] and info["precision"]==n
        assert sha256(path.read_bytes()).hexdigest()==info["file_sha256"]
        pair = read_pair(path,n)
    else:
        pair = build(values,n,report)
        write_pair(path,pair,n)
        assert read_pair(path,n)==pair
    B,C = pair
    assert B.is_symmetric() and C.is_symmetric() and C[0]==B[1]
    assert [B[0,1],B[1,1],C[1,1]]==report["line_sums"]
    old = json.loads((ROOT/"matrices_213.json").read_text())
    assert [digest(M%REDUCTION,REDUCTION) for M in pair]==old["upper_triangle_sha256"]
    coeff = recover(B,C,n)
    assert coeff==report["coefficients"]
    print("D190 matrices agree through 213 digits. All 258 direct coefficients checked at",n,"digits.",flush=True)
    info = dict(precision=n,sha256=report["sha256"],file_sha256=sha256(path.read_bytes()).hexdigest(),
                upper_triangle_sha256=[digest(M,P**n) for M in pair],
                coefficients_sha256=sha256(json.dumps(coeff,separators=(",",":")).encode()).hexdigest())
    save_once(receipt,info)
    return pair,info


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    values,source = load(OLD)
    report = preliminary(values,OLD,source)
    checked_pair(values,report,DEST/"backup")
