"""One D189 pilot run or a read-only check. Python 3.11 on Chatelet."""
import ast
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
P = 673
PLAN = {"a672": (672,64,0,1,False), "b672": (672,64,15,15,False),
        "a852": (852,128,0,1,True)}


def verify_inputs(folder):
    for path,digest in json.loads((folder/"inputs.json").read_text()).items():
        with (folder/path).open("rb") as f:
            assert sha256(f.read()).hexdigest()==digest,path


def parse(record,spec,expected):
    n,m0,k,i,move = spec
    tag,prec,index,a,b,changed,tn,tk,td,total,cs = record.strip().split("|")
    row = ast.literal_eval(cs.strip())
    assert tag=="V" and (int(prec),int(index))==(n,i)
    assert int(move)<=int(changed)<=6
    assert (int(a),int(b))==tuple(expected["label"])
    assert len(row)==17 and all(type(x) is int and 0<=x<P**n for x in row)
    assert [x%P**213 for x in row]==expected["z"]
    times = list(map(float,[tn,tk,td,total]))
    assert min(times)>0 and abs(sum(times[:3])-times[3])<0.1
    return dict(k=k,i=i,precision=n,block=m0,label=expected["label"],
                move=int(changed),times=times,z=row)


def save(path,data):
    tmp = path.with_suffix(".tmp")
    with tmp.open("x") as f:
        json.dump(data,f)
        f.write("\n")
    tmp.rename(path)


def run(name):
    n,m0,k,i,move = PLAN[name]
    verify_inputs(HERE)
    expected = json.loads((HERE/"expected.json").read_text())[f"{k}-{i}"]
    cpu = resource.getrlimit(resource.RLIMIT_CPU)[0]
    assert cpu<0 or cpu>=14400
    run = HERE/name
    run.mkdir()
    env = dict(os.environ,PREC=str(n),M0=str(m0),FIRST=str(i),LAST=str(i),MOVE=str(int(move)),
               VB=f"../../pivot_tors/vb_{k}.txt",OUT=str(run/"value.txt"),PHASE=str(run/"phase.txt"))
    start = time.time()
    with (run/"log.txt").open("xb") as log,(HERE/"pilot.m").open("rb") as script:
        proc = subprocess.Popen(["/usr/local/bin/magma","-b"],cwd=HERE.parent/"prec_852",
                                env=env,stdin=script,stdout=log,stderr=subprocess.STDOUT)
        save(run/"meta.json",dict(start=start,pid=proc.pid,cpu_limit=cpu,spec=PLAN[name],
                                  manifest=sha256((HERE/"inputs.json").read_bytes()).hexdigest()))
        print("START",name,proc.pid,flush=True)
        _,status,usage = os.wait4(proc.pid,0)
        proc.returncode = os.waitstatus_to_exitcode(status)
    done = (run/"log.txt").read_bytes().rstrip().endswith(b"DONE|55_Y_BATCH")
    info = dict(code=proc.returncode,done=done,cpu=usage.ru_utime+usage.ru_stime,
                wall=time.time()-start,rss_kib=usage.ru_maxrss)
    save(run/"exit.json",info)
    assert proc.returncode==0 and done
    value = (run/"value.txt").read_bytes()
    result = parse(value.decode(),PLAN[name],expected)
    save(run/"verified.json",dict(sha256=sha256(value).hexdigest(),times=result["times"]))
    print("PASS",name,info,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    run(sys.argv[1])
