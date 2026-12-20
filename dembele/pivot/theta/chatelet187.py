"""Stage D187 in its own directory. Matching files are reused, never replaced."""
import ast
import base64
import gzip
from hashlib import sha256
import json
import re
import shlex
import sys

from build import ROOT
from build_batch import build_batch
from worker187 import size

sys.path.insert(0,str(ROOT.parents[1]))
from remote_magma.cocalc import env,rexec

REMOTE = "two_remote_magma/pivot_lift/theta_d187"
RESULTS = ROOT / "results"


def expected_data():
    def entries(name):
        for row in (RESULTS/name).read_text().splitlines():
            if row.startswith("VALUE|"):
                _,n,a,b,z = row.split("|")
                yield [int(a),int(b)]+ast.literal_eval(z.strip())
    residues = [list(entries(f"weil_y673_{k:02d}.txt")) for k in range(16)]
    assert all(len(rows)==size(k) and all(len(v)==19 for v in rows)
               for k,rows in enumerate(residues))
    first, = entries("weil_y_lift_213.txt")
    assert first[:2]==[1,0] and [1,0]+[x%673 for x in first[2:]]==residues[0][0]
    return {"residues":residues,"first":first[2:]}


def package():
    files = {"batch.m":build_batch().encode(),
             "worker187.py":(ROOT/"theta/worker187.py").read_bytes(),
             "expected.json":json.dumps(expected_data(),separators=(",",":")).encode()}
    inputs = {name:sha256(data).hexdigest() for name,data in files.items()}
    for lib in ("exact_lists.m","padic_lib.m","witt_lib.m","padic_points.m"):
        inputs["../prec_213/"+lib] = sha256((ROOT/lib).read_bytes()).hexdigest()
    inputs["../prec_213/ly_in.m"]="5d479b3a864e6089a8fe8d9a88480d68246a5b4f8b514250dfed0bff4115778f"
    inputs["../prec_213/ymodel_in.m"]="64a41fa54c3f9662b56bc34db31f604bcb4a0820ec1416748dd01397e30de325"
    log = (RESULTS/"enumeration673_log.txt").read_text()
    for k in range(16):
        vb = f"vb_{k}.txt"
        digest, = re.findall(r"^([a-f0-9]{64})  "+re.escape(vb)+"$",log,re.M)
        inputs["../../pivot_tors/"+vb]=digest
    files["inputs.json"]=(json.dumps(inputs,sort_keys=True,indent=2)+"\n").encode()
    return files


def campaign_package():
    files = package()
    for name in ("campaign187.py","trace187.py","recognition187.py"):
        files[name] = (ROOT/"theta"/name).read_bytes()
    files["lines186.json"] = (RESULTS/"weil_y_lines_d186.json").read_bytes()
    files["release.sha256"] = "".join(sha256(data).hexdigest()+"  "+name+"\n"
                                       for name,data in sorted(files.items())).encode()
    return files


def remote(cmd,*,detach=False,limit=2000000):
    opts = {"timeout":604800,"sock_timeout":45} if detach else {"timeout":180}
    result = rexec(env(),"cd "+REMOTE+" && "+cmd,max_output=limit,**opts)
    if result.get("exit_code")!=0:
        raise RuntimeError("Check remote status before retrying. "+
                           str(result.get("stderr",""))[-500:]+str(result.get("stdout",""))[-500:])
    return result.get("stdout","")


def stage(files):
    # Use immutable content-addressed chunks, then publish with a hard link.
    # On a rerun even an interrupted transfer leaves the old files intact.
    created = rexec(env(),"mkdir -p "+REMOTE+"/upload")
    if created.get("exit_code"):
        raise RuntimeError("Could not create staging directory")
    for name,data in files.items():
        assert re.fullmatch(r"[a-zA-Z0-9_]+[.][a-z0-9]+",name)
        digest = sha256(data).hexdigest()
        info = remote(f"if test -e {name}; then sha256sum {name}; fi")
        if info:
            if info.split()[0]!=digest:
                raise RuntimeError(f"Existing {name} differs, refusing to replace it")
            continue
        encoded = base64.b64encode(gzip.compress(data,mtime=0)).decode("ascii")
        parts = []
        for i in range(0,len(encoded),56000):
            part = f"upload/{digest}.{i}"
            parts.append(part)
            remote(f"printf '%s' '{encoded[i:i+56000]}' > {part}")
        print(remote("set -e; t=$(mktemp upload/file.XXXXXX); cat "+" ".join(parts)+
                     " | base64 -d | gzip -dc > \"$t\"; "+
                     f'test "$(sha256sum "$t" | cut -d" " -f1)" = {digest}; '
                     f'ln "$t" {name}; sha256sum {name}'),end="",flush=True)


def launch(command,log):
    assert re.fullmatch(r"[a-zA-Z0-9_.-]+",log)
    return remote("set -C; exec 3> "+log+" || exit 1; "
                  "(nohup python3 -B -u "+shlex.join(command)+" >&3 2>&1 </dev/null & echo $!)",
                  detach=True)


def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=["prepare","pilot","status","stage","start","progress","audit","fetch"])
    ap.add_argument("--jobs",type=int,choices=range(1,25),default=20)
    ap.add_argument("--batch",type=int,choices=range(1,33),default=16)
    ap.add_argument("--log",default="campaign.log")
    args=ap.parse_args()
    if args.mode=="prepare":
        files=package()
        stage(files)
        print(remote("python3 -B -c 'from worker187 import check_files;print(check_files())'"))
    elif args.mode=="pilot":
        print(launch(["worker187.py","0","1","2","--move","--group","pilot"],"pilot0.log"))
        print(launch(["worker187.py","15","14","15","--group","pilot"],"pilot15.log"))
    elif args.mode=="stage":
        stage(campaign_package())
        print(remote("sha256sum -c release.sha256 && python3 -B campaign187.py --status"))
    elif args.mode=="start":
        digest = sha256(campaign_package()["release.sha256"]).hexdigest()
        print(remote(f"test \"$(sha256sum release.sha256 | cut -d' ' -f1)\" = {digest} && "
                     "sha256sum -c release.sha256 && "
                     "python3 -B -c 'from campaign187 import *; "
                     "e=json.loads((HERE/\"expected.json\").read_text()); "
                     "rows,meta=inventory(e,check_files()); "
                     "assert {(0,1),(0,2),(15,14),(15,15)}<=rows.keys(); print(len(rows))'"))
        print(launch(["campaign187.py","--jobs",str(args.jobs),"--batch",str(args.batch)],args.log))
    elif args.mode=="progress":
        print(remote("python3 -B campaign187.py --status; tail -n 8 -- "+shlex.quote(args.log)))
    elif args.mode=="audit":
        print(remote("""python3 -B - <<'PYTHON'
from campaign187 import *
from statistics import mean
e=json.loads((HERE/"expected.json").read_text())
source=check_files()
records={}
finished=set()
active=0
failed=[]
for path in sorted((HERE/"runs").glob("*/meta.json")):
    run=path.parent
    meta=json.loads(path.read_text())
    assert meta["source"]==source
    complete=(run/"verified.json").exists()
    if not complete and live(meta["pid"]):
        active+=1
    elif not complete:
        failed.append(run.name)
    if not (run/"values.txt").exists():
        continue
    rows=read_batch(run,e,finished=complete)
    for row in rows:
        key=row["k"],row["i"]
        if key in records:
            assert records[key]["z"]==row["z"]
        records[key]=row
        if complete:
            finished.add(key)
times=[r["times"][-1] for r in records.values()]
print(time.strftime("%F %T UTC",time.gmtime()),len(finished),"in closed batches,",
      len(records)-len(finished),"additional validated records,",len(records),"distinct in all")
print("Active",active,"incomplete attempts without live workers",failed)
print("Available GiB",available(),"mean per-point CPU s",round(mean(times),2) if times else None)
PYTHON"""))
    elif args.mode=="fetch":
        fetch()
    else:
        print(remote("date -u; tail -n 8 pilot*.log; "
                     "for d in runs/00_001_002_* runs/15_014_015_*; do test -d \"$d\" && "
                     "echo \"$d\" && tail -c 360 \"$d/log.txt\"; done; true"))


def fetch():
    """Transfer only completed outputs. Resume a large download by byte offset."""
    dest = RESULTS/"theta_d187"
    dest.mkdir(exist_ok=True)
    for name in ("release.sha256","inputs.json","batches.json","points.json",
                 "first_trace.json","moments.json","recognition.json","values.jsonl.gz"):
        target = dest/name
        report = remote(f"if test -f {name}; then sha256sum {name}; stat -c %s {name}; fi")
        if not report:
            print("Pending",name)
            continue
        digest,_,size = report.split()
        if target.exists():
            if sha256(target.read_bytes()).hexdigest()!=digest:
                raise ValueError(f"Local {name} conflicts with remote")
            continue
        part = dest/(name+".part")
        with part.open("ab") as out:
            while out.tell()<int(size):
                count = min(900000,int(size)-out.tell())
                b = remote(f"dd if={name} bs=1M iflag=skip_bytes,count_bytes skip={out.tell()} "
                           f"count={count} status=none | base64 -w0")
                chunk = base64.b64decode(b.strip(),validate=True)
                if len(chunk)!=count:
                    raise ValueError(f"Short download at {out.tell()} in {name}")
                out.write(chunk)
        if sha256(part.read_bytes()).hexdigest()!=digest:
            raise ValueError(f"Digest mismatch for {part}")
        part.rename(target)
        print(name,digest,flush=True)


if __name__=="__main__":
    main()
