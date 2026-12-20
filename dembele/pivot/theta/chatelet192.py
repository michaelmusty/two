"""Control D192 in the existing D191 result directory, without rebuilding D191."""
import argparse
from hashlib import sha256
import json
import re
import shlex

from campaign191 import HERE, save_once
from chatelet191 import DEST, REMOTE, host

LOCAL = DEST.parent/"theta_d192"
PROGRAM = "campaign192.py"


def record(name):
    assert re.fullmatch(r"(handover192|promote192_\d+)[.]json",name)
    data = host.remote(f"if test -f {name}; then cat {name}; fi")
    if data:
        save_once(LOCAL/name,json.loads(data))


AUDIT = """
from campaign192 import *
state = json.loads(STATE.read_text())
source = c.check_files()
assert state['source']==source
assert state['controller']==sha256((ROOT/'campaign192.py').read_bytes()).hexdigest()
expected = c.reference(ROOT/c.ARCHIVE)
data,manifest = c.inventory(expected,source,allow_live=True)
assert len(data)==sum(r['count'] for r in manifest)+2
active,observed,interrupted = [],[],[]
for row in manifest:
    if 'verified' in row:
        continue
    name = row['run']
    pid = row['meta']['pid']
    proof = ROOT/'runs'/name/'observed192.json'
    if proof.exists():
        result = json.loads(proof.read_text())
        assert result['source']==source and result['run']==name
        assert result['done'] and result['exit'] is None
        assert result['count']==row['count']==row['meta']['hi']-row['meta']['lo']+1
        assert result['sha256']==row['sha256']
        observed.append(result)
    elif c.live(pid):
        active.append(row)
    else:
        interrupted.append(name)
reserve(data,active)
pid = state["pid"]
cmd = Path(f'/proc/{pid}/cmdline')
print(json.dumps(dict(utc=c.utc(),state=state,records=len(data),available_gib=round(c.memory(),2),
        alive=cmd.exists() and b'campaign192.py' in cmd.read_bytes().split(bytes([0])),
        active=[(r['run'],r['meta']['pid'],r['count'],round(c.rss(r['meta']['pid']),2)) for r in active],
        interrupted=interrupted,observed=observed)))
"""


def status(log):
    audit = json.loads(host.remote("python3 -B - <<'PYEND'\n"+AUDIT+"\nPYEND"))
    state = audit["state"]
    assert state["controller"]==sha256((HERE/PROGRAM).read_bytes()).hexdigest()
    print(audit["utc"],audit["records"],"of 3855 checked,",len(audit["active"]),"active, target",
          state["target"],"free GiB",audit["available_gib"])
    print("Controller",state["pid"],"running",audit["alive"],"last update",state["utc"])
    print("Monitoring window",state["monitor"])
    print("Active (run, pid, count, RSS GiB)",audit["active"])
    print("Inherited batches with checked completion markers",len(audit["observed"]),
          "interrupted",audit["interrupted"])
    record("handover192.json")
    record(f'promote192_{int(state["pid"])}.json')
    for result in audit["observed"]:
        assert re.fullmatch(r"\d\d_\d{3}_\d{3}_[a-f0-9]{10}",result["run"])
        save_once(LOCAL/("observed_"+result["run"]+".json"),result)
    print(host.remote("tail -n 6 -- "+shlex.quote(log)))
    return audit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode",choices=["stage","plan","takeover","status","resume"])
    ap.add_argument("--pid",type=int)
    ap.add_argument("--ticks",type=int)
    ap.add_argument("--log",default="campaign192.log")
    args = ap.parse_args()
    host.REMOTE = REMOTE
    LOCAL.mkdir(exist_ok=True)
    data = (HERE/PROGRAM).read_bytes()
    digest = sha256(data).hexdigest()
    if args.mode=="stage":
        host.stage({PROGRAM:data})
        print(host.remote(f'test "$(sha256sum {PROGRAM} | cut -d" " -f1)" = {digest} && sha256sum -c release.sha256'))
        return
    if args.mode=="status":
        status(args.log)
        return
    cmd = [PROGRAM,args.mode,"--digest",digest]
    if args.mode in ("plan","takeover"):
        if not args.pid or not args.ticks:
            ap.error("provide the verified D191 --pid and --ticks")
        cmd += ["--pid",str(args.pid),"--ticks",str(args.ticks)]
    if args.mode=="plan":
        print(host.remote("python3 -B "+shlex.join(cmd)))
        return
    print("Launched D192 PID",host.launch(cmd,args.log),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
