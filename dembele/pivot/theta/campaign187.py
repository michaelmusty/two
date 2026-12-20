"""Restartable D187 computation. Run on Chatelet in the staged directory."""
import argparse
import collections
import fcntl
import gzip
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from worker187 import HERE, check_files, size, read_batch, write_json


def chunks(complete,limit):
    for k in range(16):
        i = 1
        while i<=size(k):
            if (k,i) in complete:
                i += 1
                continue
            lo = i
            while i<=size(k) and i<lo+limit and (k,i) not in complete:
                i += 1
            yield k,lo,i-1


def live(pid):
    status = Path(f"/proc/{pid}/status")
    try:
        s = status.read_text()
    except FileNotFoundError:
        return False
    return "magma" in s.splitlines()[0].lower() and "State:\tZ" not in s


def inventory(expected,source):
    completed,manifest = {},[]
    for path in sorted((HERE/"runs").glob("*/meta.json")):
        run = path.parent
        meta = json.loads(path.read_text())
        assert meta["source"]==source
        verified = (run/"verified.json").exists()
        status = run/"exit.json"
        if not verified and not status.exists() and live(meta["pid"]):
            raise RuntimeError("A previous worker is still active in "+run.name)
        info = {"run":run.name, "meta":meta, "verified":verified}
        if status.exists():
            info["exit"] = json.loads(status.read_text())
        rows = []
        if (run/"values.txt").exists():
            rows = read_batch(run,expected,finished=verified)
            info["sha256"] = sha256((run/"values.txt").read_bytes()).hexdigest()
        if verified:
            assert json.loads((run/"verified.json").read_text())=={
                "count":len(rows), "sha256":info["sha256"]}
        info["count"] = len(rows)
        manifest.append(info)
        for row in rows:
            key = row["k"],row["i"]
            if key in completed:
                assert completed[key]["z"]==row["z"],key
            else:
                completed[key]=row
    return completed,manifest


def available():
    for s in Path("/proc/meminfo").read_text().splitlines():
        if s.startswith("MemAvailable:"):
            return int(s.split()[1])//(1024*1024)
    raise RuntimeError("MemAvailable missing")


def status():
    now = time.time()
    active = []
    done = set()
    cpu = 0
    peaks = []
    for p in (HERE/"runs").glob("*/meta.json"):
        run = p.parent
        meta = json.loads(p.read_text())
        if (run/"verified.json").exists():
            info = json.loads((run/"exit.json").read_text())
            done.update((meta["k"],i) for i in range(meta["lo"],meta["hi"]+1))
            peaks.append(info["rss_kib"])
            cpu += info["cpu"]
        elif live(meta["pid"]):
            path = run/"values.txt"
            n = path.read_bytes().count(b"V|") if path.exists() else 0
            active.append((run.name,n,round(now-meta["start"])))
    print("UTC",time.strftime("%F %T",time.gmtime(now)),"verified batches cover",len(done),
          "in-flight records written",sum(z[1] for z in active),"active jobs",len(active),
          "completed CPU h",round(cpu/3600,2),"peak KiB",max(peaks,default=0),
          "available GiB",available())
    if active:
        print("oldest",max(active,key=lambda a:a[2]))
    for name in ("values.jsonl.gz","points.json","first_trace.json","moments.json","recognition.json"):
        if (HERE/name).exists():
            print(name,(HERE/name).stat().st_size)


def produce(jobs,batch,expected,source):
    done,manifest = inventory(expected,source)
    assert any(t["verified"] and t["meta"]["group"]=="pilot" and t["meta"]["move"]
               and t["meta"]["k"]==0 and t["meta"]["lo"]==1 for t in manifest)
    todo = collections.deque(chunks(done,batch))
    print("Initial coverage",len(done),"of 3855,",len(todo),"batches, concurrency",jobs,flush=True)
    active = {}
    next_start = time.monotonic()
    last_status = 0
    while active or todo:
        for p,task in list(active.items()):
            code = p.poll()
            if code is None:
                continue
            del active[p]
            if code:
                print("FAILED",task,"exit",code,flush=True)
        now = time.monotonic()
        if now-last_status>=600:
            status()
            last_status = now
        if todo and len(active)<jobs and now>=next_start and available()>=10:
            task = todo.popleft()
            # Reuse each expensive setup while bounding the lifetime of Magma.
            p = subprocess.Popen([sys.executable,"-B","-u",str(HERE/"worker187.py"),*map(str,task)])
            active[p]=task
            next_start = now+5
        if todo or active:
            time.sleep(2)
    done,manifest = inventory(expected,source)
    print("Validated distinct records",len(done),flush=True)
    return done,manifest


def assemble(done,manifest,source):
    assert not list(chunks(done,16)) and len(done)==3855
    raw = b"".join((json.dumps([k,i,*r["label"],r["z"]],separators=(",",":"))+"\n").encode()
                   for (k,i),r in sorted(done.items()))
    path = HERE/"values.jsonl.gz"
    if path.exists():
        assert gzip.decompress(path.read_bytes())==raw
    else:
        temp = path.with_suffix(".part")
        temp.write_bytes(gzip.compress(raw,compresslevel=3,mtime=0))
        temp.replace(path)
    report = {"records":len(done),"source":source,"sha256":sha256(path.read_bytes()).hexdigest(),
              "plain_sha256":sha256(raw).hexdigest(), "batches":manifest,
              "times":[[k,i,r["move"],*r["times"]] for (k,i),r in sorted(done.items())]}
    write_json(HERE/"batches.json",report)
    print("FULL COVERAGE",report["sha256"],flush=True)


def analyse(expected):
    from trace187 import read_values,point_sums,save_once,moments,N
    data = HERE/"values.jsonl.gz"
    values = read_values(data,expected)
    sums = point_sums(values,N)
    out = {"precision":N,"records":len(values),"sha256":sha256(data.read_bytes()).hexdigest(),
           "point_sums":sums}
    save_once(HERE/"points.json",out)
    print("Trace ready modulo 673^213, first residue",sums[0]%673,flush=True)
    cmd = ["sage","-python",str(HERE/"recognition187.py")]
    subprocess.run(cmd+["--points-only"],check=True)
    tab = json.loads((HERE/"lines186.json").read_text())
    out["lines"] = moments(values,tab,N,sums)
    save_once(HERE/"moments.json",out)
    subprocess.run(cmd,check=True)
    print("DONE|D187",flush=True)


def main():
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs",type=int,choices=range(1,25),default=20)
    ap.add_argument("--batch",type=int,choices=range(1,33),default=16)
    ap.add_argument("--status",action="store_true")
    args=ap.parse_args()
    if args.status:
        status()
        return
    lock = (HERE/"campaign.lock").open("a")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    print("D187 controller PID",os.getpid(),time.strftime("%F %T UTC",time.gmtime()),flush=True)
    source = check_files()
    expected = json.loads((HERE/"expected.json").read_text())
    for attempt in range(2):
        done,manifest = produce(args.jobs,args.batch if not attempt else 4,expected,source)
        if len(done)==3855:
            break
        print("Incomplete coverage, rechecking missing ranges",flush=True)
    assemble(done,manifest,source)
    analyse(expected)


if __name__=="__main__":
    main()
