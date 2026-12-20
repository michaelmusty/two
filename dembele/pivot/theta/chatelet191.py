"""Stage, inspect and launch D191 without changing any earlier release."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import shlex

import chatelet187 as host
import pilot189
import pilot190
from campaign191 import ARCHIVE, HERE, N, P, SCRIPT

REMOTE = "two_remote_magma/pivot_lift/theta_d191"
DEST = host.RESULTS/"theta_d191"


def package():
    verified = pilot190.verify()
    reuse = []
    for name in ("a512","b672"):
        row = verified[name]
        reuse.append(dict(k=row["k"],i=row["i"],label=row["label"],move=row["move"],
                          pilot=name,original_precision=row["precision"],precision=N,
                          z=[x%P**N for x in row["z"]]))
    files = {p:(HERE/p).read_bytes() for p in
             ("worker187.py","trace187.py","campaign187.py","probe189.py","campaign191.py")}
    files["seeds.json"] = (json.dumps(reuse,indent=2)+"\n").encode()
    fast = json.loads((pilot190.RESULTS/"inputs.json").read_text())
    old = json.loads((pilot189.OLD/"inputs.json").read_text())
    inputs = {name:d for name,d in fast.items() if name.startswith("../prec_852/")}
    inputs.update({name:d for name,d in old.items() if "/vb_" in name})
    for name in ("pilot.m","fast_points.m","fast_lib.m"):
        inputs["../theta_d190/"+name] = fast[name]
    inputs[ARCHIVE] = json.loads((pilot189.OLD/"points.json").read_text())["sha256"]
    inputs.update({name:sha256(data).hexdigest() for name,data in files.items()})
    assert len([name for name in inputs if "/vb_" in name])==16 and SCRIPT in inputs
    files["inputs.json"] = (json.dumps(inputs,sort_keys=True,indent=2)+"\n").encode()
    files["release.sha256"] = "".join(sha256(data).hexdigest()+"  "+name+"\n"
                                      for name,data in sorted(files.items())).encode()
    return files


def local(files):
    DEST.mkdir(exist_ok=True)
    for name in ("inputs.json","release.sha256","seeds.json"):
        path = DEST/name
        if not path.exists():
            path.write_bytes(files[name])
        assert path.read_bytes()==files[name],name
    return sha256(files["release.sha256"]).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action",choices=["stage","start","status","verify"])
    ap.add_argument("--jobs",type=int,choices=range(1,9),default=8)
    ap.add_argument("--log",default="campaign.log")
    ap.add_argument("--first-only",action="store_true")
    args = ap.parse_args()
    host.REMOTE = REMOTE
    if args.action=="status":
        print(host.remote("python3 -B campaign191.py --status && tail -n 12 -- "+shlex.quote(args.log)))
        return
    files = package()
    digest = local(files)
    print("D191 release digest",digest,flush=True)
    if args.action=="verify":
        return
    if args.action=="stage":
        host.stage(files)
    print(host.remote(f'test "$(sha256sum release.sha256 | cut -d" " -f1)" = {digest} && '
                      'sha256sum -c release.sha256 && python3 -B campaign191.py --status'))
    if args.action=="start":
        cmd = ["campaign191.py","--jobs",str(args.jobs)]
        if args.first_only:
            cmd.append("--first-only")
        print("Controller PID",host.launch(cmd,args.log),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
