"""Scale the live D191 queue. Keep the D191 worker, parser and archive unchanged."""
import argparse
from collections import deque
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import select
import shutil
import signal
import time

import campaign191 as c

ROOT = c.HERE
STATE = ROOT/"state192.json"
WINDOW = 2*3600
RESERVE = 12.0
PEAK = 4.25
STAGGER = 12
RELEASE = "5da28f16429592f57aa1a42da68a99edbf8771dd08b853a9422c6bb4f88bbfa7"


def publish(path,data):
    tmp = path.with_suffix(".part")
    tmp.write_text(json.dumps(data,indent=2)+"\n")
    tmp.replace(path)


def process(pid):
    # Return start ticks and parent. PID alone is not a process identity.
    tail = Path(f"/proc/{pid}/stat").read_text().rsplit(")",1)[1].split()
    return int(tail[19]),int(tail[1]),tail[0]


def running(pid,ticks):
    try:
        start,_,state = process(pid)
        return start==ticks and state not in ("X","Z")
    except (FileNotFoundError,ProcessLookupError):
        return False


def reserve(done,workers):
    """Exclude both finished rows and every unwritten suffix of a live batch."""
    covered = set(done)
    for info in workers:
        m = info["meta"]
        keys = [(m["k"],i) for i in range(m["lo"],m["hi"]+1)]
        count = info["count"]
        assert 0<=count<=len(keys) and all(t in done for t in keys[:count])
        assert covered.isdisjoint(keys[count:]),"overlapping assignment"
        covered.update(keys)
    tasks = list(c.chunks(covered,16))
    assert sum(hi-lo+1 for _,lo,hi in tasks)+len(covered)==3855
    return tasks


def check_parent(pid,ticks):
    path = Path(f"/proc/{pid}")
    assert pid>1 and process(pid)[0]==ticks and (path/"cwd").resolve()==ROOT
    assert (path/"cmdline").read_bytes().rstrip(b"\0").split(b"\0")==[
        b"python3",b"-B",b"-u",b"campaign191.py",b"--jobs",b"8"]
    assert (path/"fd/4").samefile(ROOT/"campaign.lock")
    assert "FLOCK" in (path/"fdinfo/4").read_text()


def handover_plan(pid,ticks,expected,source):
    check_parent(pid,ticks)
    done,manifest = c.inventory(expected,source,allow_live=True)
    assert c.FIRST<=done.keys() and (ROOT/"warmup.json").exists()
    children = {int(p) for p in Path(f"/proc/{pid}/task/{pid}/children").read_text().split()}
    workers = [r for r in manifest if "verified" not in r]
    assert {r["meta"]["pid"] for r in workers}==children and len(children)==len(workers)==8
    for info in workers:
        m = info["meta"]
        p = m["pid"]
        birth,parent,state = process(p)
        assert parent==pid and state not in ("Z","X") and c.live(p)
        assert (Path(f"/proc/{p}/fd/1")).samefile(ROOT/"runs"/info["run"]/"log.txt")
        assert (Path(f"/proc/{p}/fd/4")).samefile(ROOT/"campaign.lock")
        assert info["count"]<m["hi"]-m["lo"]+1 and m["stage"]=="main"
        info["ticks"] = birth
    tasks = reserve(done,workers)
    assert sum(r["count"] for r in manifest)+2==len(done)
    return done,workers,tasks


def takeover(pid,ticks,expected,source,receipt):
    """Freeze only the old scheduler. Verify its children again before retiring it."""
    handover_plan(pid,ticks,expected,source)
    fd = os.pidfd_open(pid)
    try:
        check_parent(pid,ticks)
        signal.pidfd_send_signal(fd,signal.SIGSTOP)
        try:
            for _ in range(100):
                if process(pid)[2]=="T":
                    break
                time.sleep(0.02)
            assert process(pid)[2]=="T"
            done,workers,tasks = handover_plan(pid,ticks,expected,source)
            receipt.update(utc=c.utc(),old_pid=pid,old_ticks=ticks,records=len(done),
                           inherited=workers,first_tasks=tasks[:4])
            c.save_once(ROOT/"handover192.json",receipt)
            signal.pidfd_send_signal(fd,signal.SIGTERM)
        finally:
            signal.pidfd_send_signal(fd,signal.SIGCONT)
        poll = select.poll()
        poll.register(fd,select.POLLIN)
        assert poll.poll(10000),"old controller still running"
        print(c.utc(),"HANDOVER",len(done),"checked, keeping",len(workers),"workers",flush=True)
        return done,workers,tasks
    finally:
        os.close(fd)


def pressure():
    counts = {}
    for line in Path("/proc/vmstat").read_text().splitlines():
        k,v = line.split()
        if k in ("pswpout","oom_kill"):
            counts[k] = int(v)
    return counts["pswpout"]*os.sysconf("SC_PAGE_SIZE")/2**20,counts["oom_kill"]


def margin(free,used,target,peak):
    # Available GiB net of further RSS growth for all live and proposed workers.
    return free-sum(max(0,peak-x) for x in used)-max(0,target-len(used))*peak


def assess(samples,baseline):
    """Samples are (elapsed, checked, workers, projected free at 16, swap MiB, OOM, load)."""
    start,stop = samples[0],samples[-1]
    span = stop[0]-start[0]
    rate = 3600*(stop[1]-start[1])/span if span else 0
    floor = min(s[3] for s in samples)
    swap = stop[4]-start[4]
    failures = stop[5]-start[5]
    load = max(s[6] for s in samples)
    full = sum(s[2]>=12 for s in samples)/len(samples)
    holds = []
    if span<WINDOW: holds.append("monitoring")
    if full<0.90: holds.append("concurrency")
    if rate<baseline: holds.append("throughput")
    if floor<RESERVE: holds.append("memory")
    if swap>64 or failures: holds.append("memory pressure")
    if load>20: holds.append("CPU load")
    return dict(seconds=int(span),points=stop[1]-start[1],points_per_hour=round(rate,2),
                baseline_per_hour=round(baseline,2),min_projected_free_gib=round(floor,2),
                swap_out_mib=round(swap,2),oom_kills=failures,peak_load=round(load,2),
                full_fraction=round(full,3),holds=holds)


def released(lock):
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False


def observe_old(run,meta,source,expected):
    # A reparented process has no wait4 status available to us. Retain the
    # D191 interrupted-run semantics and a separate record of the actual checks.
    data = (run/"values.txt").read_bytes()
    complete = (run/"log.txt").read_bytes().rstrip().endswith(b"DONE|55_Y_BATCH")
    assert complete,run.name
    rows = c.rows(data,meta,expected,closed=True)
    proof = dict(run=run.name,source=source,count=len(rows),sha256=sha256(data).hexdigest(),
                 done=complete,utc=c.utc(),exit=None)
    c.save_once(run/"observed192.json",proof)
    print(c.utc(),"OBSERVED",run.name,len(rows),"checked rows and completion marker",flush=True)
    return proof


def supervise(done,workers,tasks,expected,source,digest,lock,baseline):
    pending = deque(tasks)
    active = {}
    for r in workers:
        meta = r["meta"]
        active[meta["pid"]] = [None,ROOT/"runs"/r["run"],meta,r["ticks"],r["count"],0]
    held = not workers
    peak = PEAK
    count = len(done)
    now = time.monotonic()
    next_start = now
    next_sample = next_report = now
    samples = deque()
    report = {}
    observed = []
    first_twelve = None
    limit = 12
    while active or pending:
        for pid,job in list(active.items()):
            proc,run,meta,ticks,seen,size = job
            exited = False
            if proc is None:
                if not running(pid,ticks):
                    observed.append(observe_old(run,meta,source,expected))
                    exited = True
            else:
                child,status,usage = os.wait4(pid,os.WNOHANG)
                if child:
                    proc.returncode = os.waitstatus_to_exitcode(status)
                    proof = c.finish(run,meta,proc.returncode,usage,expected)
                    peak = max(peak,proof["rss_kib"]/2**20+0.25)
                    exited = True
            if exited:
                count += meta["hi"]-meta["lo"]+1-seen
                del active[pid]
                continue
            path = run/"values.txt"
            if path.exists() and path.stat().st_size!=size:
                raw = path.read_bytes()
                rows = c.rows(raw,meta,expected)
                assert len(rows)>=seen
                if len(rows)>seen:
                    count += len(rows)-seen
                    print(c.utc(),"CHECKED",run.name,len(rows),"total",count,flush=True)
                job[4:] = [len(rows),len(raw)]
        if not held:
            # The original workers keep their inherited lock until the last
            # one exits. All new workers inherit our own open file description.
            held = released(lock)
            if not held and not any(j[0] is None for j in active.values()):
                raise RuntimeError("another process holds campaign.lock")
            if held:
                print(c.utc(),"D191 campaign lock transferred",flush=True)
        now = time.monotonic()
        used = [c.rss(pid) for pid in active]
        free = c.memory()
        load = os.getloadavg()[0]
        if first_twelve is None and len(active)==12:
            first_twelve = c.utc()
            next_sample = next_report = now
            print(first_twelve,"TWELVE ACTIVE, monitoring for",WINDOW,"seconds",flush=True)
        if now>=next_sample:
            swap,oom = pressure()
            if first_twelve and limit==12:
                samples.append((now,count,len(active),margin(free,used,16,peak),swap,oom,load))
                while len(samples)>1 and now-samples[1][0]>=WINDOW:
                    samples.popleft()
                report = assess(samples,baseline)
                if not report["holds"] and len(active)==12 and len(pending)>=4:
                    # Recheck the program and every current row before the increase.
                    assert c.check_files()==source
                    current,manifest = c.inventory(expected,source,allow_live=True)
                    assert count<=len(current) and len(current)==2+sum(r["count"] for r in manifest)
                    event = dict(utc=c.utc(),pid=os.getpid(),records=len(current),metrics=report,
                                 controller=digest,source=source,workers=sorted(active))
                    c.save_once(ROOT/f"promote192_{os.getpid()}.json",event)
                    print(c.utc(),"PROMOTE to 16",report,flush=True)
                    limit = 16
                    next_report = now
            next_sample = now+30
        if now>=next_report:
            state = dict(utc=c.utc(),pid=os.getpid(),source=source,controller=digest,records=count,
                         target=limit,first_twelve=first_twelve,monitor=report,remaining_batches=len(pending),
                         available_gib=round(free,2),load=round(load,2),observed=observed,
                         workers=[dict(pid=pid,run=j[1].name,count=j[4],adopted=j[0] is None) for pid,j in active.items()])
            publish(STATE,state)
            print(c.utc(),"target",limit,"active",len(active),"checked",count,"free GiB",round(free,2),
                  "load",round(load,2),"gate",report.get("holds",[]),flush=True)
            next_report = now+60
        if (pending and len(active)<limit and now>=next_start and load<22 and
                margin(free,used,len(active)+1,peak)>=RESERVE):
            if shutil.disk_usage(ROOT).free<2*c.GIB:
                raise RuntimeError("Low disk space")
            proc,run,meta = c.start(pending.popleft(),"main",source,lock)
            active[proc.pid] = [proc,run,meta,None,0,0]
            next_start = now+STAGGER
            next_report = 0
        if active or pending:
            time.sleep(4)
    assert held and count==3855 and c.check_files()==source
    data,manifest = c.inventory(expected,source)
    assert len(data)==2+sum(r["count"] for r in manifest)==3855
    c.assemble(data,manifest,source)
    publish(STATE,dict(utc=c.utc(),pid=os.getpid(),controller=digest,source=source,records=3855,
                       complete=True,workers=[],target=0,observed=observed,monitor=report))


def main():
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("mode",choices=("plan","takeover","resume"))
    ap.add_argument("--pid",type=int)
    ap.add_argument("--ticks",type=int)
    ap.add_argument("--digest",required=True)
    args = ap.parse_args()
    digest = sha256(Path(__file__).read_bytes()).hexdigest()
    assert digest==args.digest
    assert sha256((ROOT/"release.sha256").read_bytes()).hexdigest()==RELEASE
    source = c.check_files()
    expected = c.reference(ROOT/c.ARCHIVE)
    warm = json.loads((ROOT/"warmup.json").read_text())
    assert warm["source"]==source and not (ROOT/"batches.json").exists()
    baseline = 26.0
    if args.mode=="plan":
        done,workers,tasks = handover_plan(args.pid,args.ticks,expected,source)
        used = [c.rss(w["meta"]["pid"]) for w in workers]
        free = c.memory()
        print(json.dumps(dict(utc=c.utc(),source=source,controller=digest,records=len(done),
                              old_workers=[w["meta"]["pid"] for w in workers],
                              old_unfinished=3855-len(done)-sum(y-x+1 for _,x,y in tasks),
                              pending=len(tasks),first_new=tasks[:4],available_gib=round(free,2),
                              projected_free_at_16=round(margin(free,used,16,PEAK),2),
                              pressure=pressure(),load=os.getloadavg())))
        return
    cpu = resource.getrlimit(resource.RLIMIT_CPU)[0]
    assert cpu==-1 or cpu>=86400
    coordinator = (ROOT/"controller192.lock").open("a")
    fcntl.flock(coordinator,fcntl.LOCK_EX|fcntl.LOCK_NB)
    lock = (ROOT/"campaign.lock").open("a")
    print(c.utc(),"D192",args.mode,"PID",os.getpid(),"CPU limit",cpu,"digest",digest,flush=True)
    if args.mode=="takeover":
        assert not (ROOT/"handover192.json").exists() and not released(lock)
        assert c.memory()>48 and shutil.disk_usage(ROOT).free>=2*c.GIB
        receipt = dict(pid=os.getpid(),source=source,controller=digest,baseline_per_hour=baseline,
                       window_seconds=WINDOW,peak_budget_gib=PEAK,reserve_gib=RESERVE)
        done,workers,tasks = takeover(args.pid,args.ticks,expected,source,receipt)
    else:
        assert released(lock)
        done,manifest = c.inventory(expected,source)
        assert c.FIRST<=done.keys() and len(done)==2+sum(r["count"] for r in manifest)
        workers = []
        tasks = reserve(done,workers)
    supervise(done,workers,tasks,expected,source,digest,lock,baseline)


if __name__=="__main__":
    main()
