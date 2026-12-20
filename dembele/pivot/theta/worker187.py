"""Run and validate one D187 batch on Chatelet. Standard library only."""
import argparse
import ast
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import subprocess
import time
import uuid

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "prec_213"
N = 213
P = 673
MOD = P**N


def size(k):
    assert 0 <= k < 16
    return 15 if k==15 else 256


def check_files(k=None):
    inputs = json.loads((HERE/"inputs.json").read_text())
    for name,digest in inputs.items():
        if "vb_" in name and k is not None and not name.endswith(f"/vb_{k}.txt"):
            continue
        if sha256((HERE/name).read_bytes()).hexdigest() != digest:
            raise ValueError("input digest mismatch for "+name)
    return inputs["batch.m"]


def parse(line,k,expected):
    tag,n,i,a,b,move,tn,tk,td,total,coeff = line.split("|")
    i,a,b = int(i),int(a),int(b)
    z = ast.literal_eval(coeff.strip())
    assert tag=="V" and int(n)==N and 1<=i<=size(k)
    assert len(z)==17 and all(type(c) is int and 0<=c<MOD for c in z)
    assert [a,b]+[c%P for c in z]==expected["residues"][k][i-1], (k,i,a,b)
    if (k,i)==(0,1):
        assert z==expected["first"], "first orbit changed at full precision"
    return {"k":k, "i":i, "label":[a,b], "move":int(move),
            "times":list(map(float,(tn,tk,td,total))), "z":z}


def read_batch(run,expected,finished=True):
    meta = json.loads((run/"meta.json").read_text())
    k,lo,hi = meta["k"],meta["lo"],meta["hi"]
    if finished:
        status = json.loads((run/"exit.json").read_text())
        assert status["code"]==0 and status["done"]
    lines = (run/"values.txt").read_bytes().splitlines(keepends=True)
    rows = []
    for raw in lines:
        if not finished and not raw.endswith(b"\n"):
            break
        if raw.strip():
            rec = parse(raw.decode(),k,expected)
            assert rec["i"]==lo+len(rows) and rec["i"]<=hi
            rows.append(rec)
    assert not finished or len(rows)==hi-lo+1
    return rows


def write_json(path,data):
    tmp = path.with_suffix(".part")
    with tmp.open("x") as f:
        json.dump(data,f)
        f.write("\n")
    tmp.rename(path)


def run_batch(k,lo,hi,move=False,group="main"):
    assert 1<=lo<=hi<=size(k)
    cpu = resource.getrlimit(resource.RLIMIT_CPU)[0]
    assert cpu==-1 or cpu>=max(3600,(hi-lo+1)*1800), cpu
    source = check_files(k)
    expected = json.loads((HERE/"expected.json").read_text())
    run = HERE/"runs"/f"{k:02d}_{lo:03d}_{hi:03d}_{uuid.uuid4().hex[:10]}"
    run.mkdir(parents=True)
    start = time.time()
    meta = {"k":k,"lo":lo,"hi":hi,"start":start,"move":move,"source":source,
            "group":group,"cpu_limit":cpu}
    env = dict(os.environ,PREC=str(N),M0="16",FIRST=str(lo),LAST=str(hi),
               VB=f"../../pivot_tors/vb_{k}.txt",OUT=str(run/"values.txt"),MOVE=str(int(move)))
    with (run/"log.txt").open("xb") as log,(HERE/"batch.m").open("rb") as source_file:
        proc = subprocess.Popen(["/usr/local/bin/magma","-b"],env=env,cwd=MODEL,
                                stdin=source_file,stdout=log,stderr=subprocess.STDOUT)
        meta["pid"] = proc.pid
        write_json(run/"meta.json",meta)
        print("START",run.name,proc.pid,flush=True)
        _,status,usage = os.wait4(proc.pid,0)
        proc.returncode = os.waitstatus_to_exitcode(status)
    result = {"code":proc.returncode, "done":(run/"log.txt").read_bytes().rstrip().endswith(b"DONE|55_Y_BATCH"),
              "rss_kib":usage.ru_maxrss, "cpu":usage.ru_utime+usage.ru_stime, "wall":time.time()-start}
    write_json(run/"exit.json",result)
    rows = read_batch(run,expected)
    write_json(run/"verified.json",{"count":len(rows),"sha256":sha256((run/"values.txt").read_bytes()).hexdigest()})
    print("PASS",run.name,len(rows),result,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    for field in ("k","lo","hi"):
        ap.add_argument(field,type=int)
    ap.add_argument("--move",action="store_true")
    ap.add_argument("--group",default="main")
    run_batch(**vars(ap.parse_args()))
