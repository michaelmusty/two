"""D191. Detached 512-digit controller on Chatelet. Python standard library."""
import argparse
from collections import deque
import fcntl
import gzip
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import time
import uuid

from campaign187 import chunks, live
from probe189 import parse
from trace187 import label, P, size, save_once

HERE = Path(__file__).resolve().parent
ARCHIVE = "../theta_d187/values.jsonl.gz"
SCRIPT = "../theta_d190/pilot.m"
N, BLOCK = 512, 64
SEEDS = {(0,1), (15,15)}
GIB = 2**30
# Four consecutive new records from each of eight input files.
FIRST = {(k,i+(k==0)) for k in range(8) for i in range(1,5)}


def utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())


def check_files(root=HERE):
    for line in (root/"release.sha256").read_text().splitlines():
        digest,name = line.split()
        assert sha256((root/name).read_bytes()).hexdigest()==digest,name
    inputs = root/"inputs.json"
    for name,digest in json.loads(inputs.read_bytes()).items():
        assert sha256((root/name).read_bytes()).hexdigest()==digest,name
    return sha256(inputs.read_bytes()).hexdigest()


def reference(path):
    expected = {}
    with gzip.open(path,"rt") as f:
        for line in f:
            k,i,a,b,z = json.loads(line)
            assert 1<=i<=size(k) and [a,b]==label(k,i) and (k,i) not in expected
            assert len(z)==17 and all(type(x) is int and 0<=x<P**213 for x in z)
            expected[k,i] = dict(label=[a,b],z=z)
    assert len(expected)==3855
    return expected


def seeds(path,expected):
    done = {}
    for row in json.loads(path.read_text()):
        key = row["k"],row["i"]
        assert key in SEEDS and key not in done and row["precision"]==N
        assert len(row["z"])==17 and all(type(x) is int and 0<=x<P**N for x in row["z"])
        assert dict(label=row["label"],z=[x%P**213 for x in row["z"]])==expected[key]
        done[key] = row
    assert done.keys()==SEEDS
    return done


def rows(data,meta,expected,closed=False):
    k,lo,hi = (meta[t] for t in ("k","lo","hi"))
    assert 1<=lo<=hi<=size(k)
    records = []
    for raw in data.splitlines(keepends=True):
        if not raw.endswith(b"\n"):
            assert not closed
            break
        if raw.strip():
            i = lo+len(records)
            assert i<=hi and (k,i) not in SEEDS
            records.append(parse(raw.decode(),(N,BLOCK,k,i,False),expected[k,i]))
    if closed:
        assert len(records)==hi-lo+1
    return records


def read_run(run,expected,source):
    meta = json.loads((run/"meta.json").read_text())
    assert meta["source"]==source
    report = run/"verified.json"
    closed = report.exists()
    path = run/"values.txt"
    data = path.read_bytes() if path.exists() else b""
    records = rows(data,meta,expected,closed)
    info = dict(run=run.name,meta=meta,count=len(records),sha256=sha256(data).hexdigest())
    if closed:
        proof = json.loads(report.read_text())
        assert proof["count"]==len(records) and proof["sha256"]==info["sha256"]
        assert proof["exit"]==0 and proof["done"]
        info["verified"] = proof
    return records,info


def inventory(expected,source,root=HERE,allow_live=False):
    done = seeds(root/"seeds.json",expected)
    manifest = []
    for path in sorted((root/"runs").glob("*/meta.json")):
        records,info = read_run(path.parent,expected,source)
        if not allow_live and "verified" not in info and live(info["meta"]["pid"]):
            raise RuntimeError("Still active "+info["run"])
        manifest.append(info)
        for row in records:
            key = row["k"],row["i"]
            if key in done:
                assert done[key]["z"]==row["z"],key
            done[key] = row
    return done,manifest


def memory():
    for s in Path("/proc/meminfo").read_text().splitlines():
        if s.startswith("MemAvailable:"):
            return int(s.split()[1])/2**20
    raise RuntimeError("Missing MemAvailable")


def rss(pid):
    try:
        for s in Path(f"/proc/{pid}/status").read_text().splitlines():
            if s.startswith("VmRSS:"):
                return int(s.split()[1])/2**20
    except (FileNotFoundError,ProcessLookupError):
        pass
    return 0.0


def enough(free,used,cap):
    # Reserve future growth for each live worker as well as the next one.
    return free >= 6+cap+sum(max(0,cap-x) for x in used)


def start(task,stage,source,lock):
    k,lo,hi = task
    run = HERE/"runs"/f"{k:02d}_{lo:03d}_{hi:03d}_{uuid.uuid4().hex[:10]}"
    run.mkdir(parents=True)
    env = dict(os.environ,PREC=str(N),M0=str(BLOCK),FIRST=str(lo),LAST=str(hi),MOVE="0",
               VB=f"../../pivot_tors/vb_{k}.txt",OUT=str(run/"values.txt"),PHASE=str(run/"phase.txt"))
    with (run/"log.txt").open("xb") as log,(HERE/SCRIPT).open("rb") as script:
        p = subprocess.Popen(["/usr/local/bin/magma","-b"],cwd=HERE.parent/"prec_852",
                             env=env,stdin=script,stdout=log,stderr=subprocess.STDOUT,
                             pass_fds=(lock.fileno(),))
    meta = dict(k=k,lo=lo,hi=hi,start=time.time(),pid=p.pid,stage=stage,source=source)
    save_once(run/"meta.json",meta)
    print(utc(),"START",stage,run.name,p.pid,flush=True)
    return p,run,meta


def finish(run,meta,code,usage,expected):
    data = (run/"values.txt").read_bytes()
    done = (run/"log.txt").read_bytes().rstrip().endswith(b"DONE|55_Y_BATCH")
    assert code==0 and done, (run.name,code,done)
    records = rows(data,meta,expected,True)
    proof = dict(count=len(records),sha256=sha256(data).hexdigest(),exit=code,done=done,
                 wall=time.time()-meta["start"],cpu=usage.ru_utime+usage.ru_stime,rss_kib=usage.ru_maxrss)
    save_once(run/"verified.json",proof)
    print(utc(),"PASS",run.name,proof,flush=True)
    return proof


def produce(tasks,stage,jobs,expected,source,lock,cap):
    todo = deque(tasks)
    active = {}
    next_start = last_report = 0
    floor = memory()
    peak = concurrent = 0
    started = time.monotonic()
    while active or todo:
        for p,(run,meta,seen) in list(active.items()):
            pid,status,usage = os.wait4(p.pid,os.WNOHANG)
            if pid:
                p.returncode = os.waitstatus_to_exitcode(status)
                del active[p]
                proof = finish(run,meta,p.returncode,usage,expected)
                peak = max(peak,proof["rss_kib"]/2**20)
                cap = max(cap,peak+0.25)
                continue
            path = run/"values.txt"
            if path.exists() and path.stat().st_size!=seen:
                data = path.read_bytes()
                complete = rows(data,meta,expected)
                active[p] = run,meta,len(data)
                if complete:
                    print(utc(),"CHECKED",run.name,len(complete),flush=True)
        now = time.monotonic()
        free = memory()
        floor = min(free,floor)
        used = [rss(p.pid) for p in active]
        concurrent = max(concurrent,len(active))
        if now-last_report>=300:
            print(utc(),stage,len(todo),"pending batches,",len(active),"active, GiB available",
                  round(free,2),"RSS",[round(x,2) for x in used],flush=True)
            last_report = now
        if todo and len(active)<jobs and now>=next_start and enough(free,used,cap):
            if shutil.disk_usage(HERE).free<2*GIB:
                raise RuntimeError("Low disk space")
            p,run,meta = start(todo.popleft(),stage,source,lock)
            active[p] = run,meta,0
            next_start = now+8
        if todo or active:
            time.sleep(4)
    return dict(elapsed_s=round(time.monotonic()-started,2),min_available_gib=round(floor,3),
                peak_worker_gib=round(peak,3),max_workers=concurrent)


def assemble(done,manifest,source,root=HERE):
    assert len(done)==3855 and not list(chunks(done,16))
    path = root/"values.jsonl.gz"
    raw = b"".join((json.dumps([k,i,*r["label"],r["z"]],separators=(",",":"))+"\n").encode()
                   for (k,i),r in sorted(done.items()))
    if not path.exists():
        temp = path.with_suffix(".part")
        temp.write_bytes(gzip.compress(raw,compresslevel=3,mtime=0))
        temp.replace(path)
    assert gzip.decompress(path.read_bytes())==raw
    record = dict(precision=N,records=len(done),source=source,sha256=sha256(path.read_bytes()).hexdigest(),
                  plain_sha256=sha256(raw).hexdigest(),batches=manifest)
    save_once(root/"batches.json",record)
    print(utc(),"FULL COVERAGE",record["sha256"],flush=True)


def plan_first(done):
    all_keys = {(k,i) for k in range(16) for i in range(1,size(k)+1)}
    return list(chunks(all_keys-(FIRST-set(done)),4))


def run(args):
    lock = (HERE/"campaign.lock").open("a")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    cpu = resource.getrlimit(resource.RLIMIT_CPU)[0]
    assert cpu==-1 or cpu>=86400, cpu
    print(utc(),"D191 PID",os.getpid(),"CPU limit",cpu,flush=True)
    source = check_files()
    expected = reference(HERE/ARCHIVE)
    done,manifest = inventory(expected,source)
    print(utc(),len(done),"of 3855 verified",flush=True)
    warm = HERE/"warmup.json"
    if not warm.exists():
        tasks = plan_first(done)
        info = produce(tasks,"warmup",args.jobs,expected,source,lock,4.0)
        done,manifest = inventory(expected,source)
        assert FIRST<=done.keys()
        info.update(source=source,utc=utc(),points=len(FIRST),
                    mean_point_cpu_s=sum(done[key]["times"][-1] for key in FIRST)/len(FIRST),
                    batches=[r for r in manifest if r["meta"]["stage"]=="warmup"])
        save_once(warm,info)
    info = json.loads(warm.read_text())
    assert info["source"]==source and FIRST<=done.keys()
    peak = max([info["peak_worker_gib"]]+[r["verified"]["rss_kib"]/2**20 for r in manifest if "verified" in r])
    print(utc(),"32 WARMUP POINTS VERIFIED, mean CPU s",info["mean_point_cpu_s"],
          "peak GiB",peak,"minimum free GiB",info["min_available_gib"],flush=True)
    if args.first_only:
        return
    if (peak>5 or info["min_available_gib"]<4) and args.jobs>4:
        print(utc(),"Reducing to four workers after memory check",flush=True)
        args.jobs = 4
    todo = list(chunks(done,16))
    if todo:
        print(utc(),"PRODUCTION",3855-len(done),"remaining,",len(todo),"batches, up to",args.jobs,"workers",flush=True)
        produce(todo,"main",args.jobs,expected,source,lock,max(4,peak+0.25))
        done,manifest = inventory(expected,source)
    assemble(done,manifest,source)


def status():
    source = check_files()
    expected = reference(HERE/ARCHIVE)
    done,manifest = inventory(expected,source,allow_live=True)
    active = []
    incomplete = []
    for row in manifest:
        if "verified" not in row:
            pid = row["meta"]["pid"]
            if live(pid):
                active.append((row["run"],pid,row["count"],round(rss(pid),2)))
            else:
                incomplete.append(row["run"])
    print(utc(),len(done),"of 3855 checked, including 2 pilots.",
          len(FIRST&done.keys()),"of 32 warmup points.",len(active),"active,",
          round(memory(),2),"GiB available.",flush=True)
    print("Active (run, pid, complete, RSS GiB)",active,"interrupted",incomplete)
    print("First tasks",plan_first(done),"archive ready",(HERE/"batches.json").is_file())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs",type=int,choices=range(1,9),default=8)
    ap.add_argument("--first-only",action="store_true")
    ap.add_argument("--status",action="store_true")
    args = ap.parse_args()
    if args.status:
        status()
    else:
        run(args)
