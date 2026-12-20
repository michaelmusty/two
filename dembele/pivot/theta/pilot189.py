"""D189. Stage a separate pilot directory. No change to the D187 archive."""
from hashlib import sha256
import json
import re
import sys

import chatelet187 as host
from build import replace_once
from build_batch import build_batch
from probe189 import HERE, PLAN, parse
from trace187 import label, read_values, save_once

REMOTE = "two_remote_magma/pivot_lift/theta_d189"
RESULTS = host.RESULTS/"theta_d189"
OLD = host.RESULTS/"theta_d187"
MODEL = "d10dffb9f25636fd4f32fd4cc8bd71339cf48f5b013d6331c713dd46f020f6b3"


def script():
    src = build_batch()
    ref = json.loads((OLD/"inputs.json").read_text())
    assert sha256(src.encode()).hexdigest()==ref["batch.m"]
    for token,label in [('load "ly_in.m";',"model"),('Y88 := ProductP(Y44,Y44,201);',"products"),
                       ('R2 := W2inv*W2;',"spaces"),('body := Read(VB);',"records"),
                       ('g,gp,h := LiftRecord(rec);',"newton"),('U,V,C := Coordinates(G,H,J,I,cols);',"kernel"),
                       ('ans := Eval(U,V,C);',"determinants")]:
        src = replace_once(src,token,token+'\n    PrintFile(GetEnv("PHASE"),Sprintf("'+label+'|%o",Cputime(started)));')
    return src.encode()


def package():
    old = json.loads((OLD/"inputs.json").read_text())
    expected = {}
    values = read_values(OLD/"values.jsonl.gz",host.expected_data())
    assert sha256((OLD/"values.jsonl.gz").read_bytes()).hexdigest()==json.loads((OLD/"points.json").read_text())["sha256"]
    for _,_,k,i,_ in PLAN.values():
        a,b = label(k,i)
        expected[f"{k}-{i}"] = dict(label=[a,b],z=values[a,b])
    files = {"pilot.m":script(),"probe189.py":(HERE/"probe189.py").read_bytes(),
             "expected.json":(json.dumps(expected,sort_keys=True)+"\n").encode()}
    manifest = {p.replace("prec_213","prec_852"):digest for p,digest in old.items()
                if p.startswith("../prec_213/") or p.endswith(("/vb_0.txt","/vb_15.txt"))}
    manifest["../prec_852/ly_in.m"] = MODEL
    manifest.update({name:sha256(data).hexdigest() for name,data in files.items()})
    files["inputs.json"] = (json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
    return files


def status(plan=PLAN):
    return host.remote("date -u; free -h; for i in "+" ".join(plan)+"""; do
      echo "$i"; test ! -f "$i.log" || tail -n 5 "$i.log"
      test ! -f "$i/phase.txt" || cat "$i/phase.txt"
      if test -f "$i/exit.json"; then cat "$i/exit.json"; tail -c 340 "$i/log.txt"
      elif test -f "$i/meta.json"; then ps -p "$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["pid"])' "$i/meta.json")" -o pid,etime,time,pcpu,rss; fi
    done; true""")


def model():
    result = json.loads(host.remote("python3 -B - <<'PYEND'\n"+
                       (HERE/"model189.py").read_text()+"\nPYEND"))
    old = json.loads((OLD/"inputs.json").read_text())
    assert result["sha256"]==[old["../prec_213/ly_in.m"],MODEL]
    save_once(RESULTS/"reduction.json",result)
    print(result)


def validate(name,packet,files,plan=PLAN):
    spec = plan[name]
    n,m0,k,i,move = spec
    meta = packet["meta"]
    assert meta["manifest"]==sha256(files["inputs.json"]).hexdigest()
    assert tuple(meta["spec"])==spec
    assert packet["exit"]["done"] and packet["exit"]["code"]==0
    assert packet["exit"]["rss_kib"]>0 and packet["exit"]["wall"]>0
    assert packet["log"].rstrip().endswith("DONE|55_Y_BATCH")
    assert sha256(packet["value"].encode()).hexdigest()==packet["verified"]["sha256"]
    expected = json.loads(files["expected.json"])[f"{k}-{i}"]
    result = parse(packet["value"],spec,expected)
    assert packet["verified"]["times"]==result["times"]
    stages = [row.split("|") for row in packet["phase"].splitlines()]
    assert [x for x,_ in stages]==["model","products","spaces","records",
                                   "newton","kernel","determinants"]
    times = [float(t) for _,t in stages]
    assert times==sorted(times) and times[-1]<=packet["exit"]["cpu"]+0.1
    setup, = re.findall(r"S55\|setup ([0-9.]+) s, records "+str(i)+r"\.\."+str(i),
                        packet["log"])
    setup = float(setup)
    assert times[3]<=setup<=times[4] and abs(times[-1]-setup-result["times"][-1])<0.5
    return dict(result,setup=setup,**packet["exit"])


def fetch(files,plan=PLAN,dest=RESULTS):
    # Only transfer closed, validated results, including the original value text.
    for name in plan:
        path = dest/(name+".json")
        if path.exists():
            validate(name,json.loads(path.read_text()),files,plan)
            continue
        result = host.remote(f"""python3 -B - <<'PY'
from pathlib import Path
import json
d = Path("{name}")
if (d/"verified.json").exists():
    packet = {{key:json.loads((d/(key+".json")).read_text()) for key in ("meta","exit","verified")}}
    packet.update({{key:(d/(key+".txt")).read_text() for key in ("value","log","phase")}})
    print(json.dumps(packet))
elif (d/"exit.json").exists():
    raise ValueError("no validation for "+d.name)
PY""")
        if result.strip():
            packet = json.loads(result)
            validate(name,packet,files,plan)
            save_once(path,packet)
            print("Fetched",name,flush=True)
        else:
            print("Pending",name,flush=True)


def verify(files):
    assert (RESULTS/"inputs.json").read_bytes()==files["inputs.json"]
    check = json.loads((RESULTS/"reduction.json").read_text())
    assert check["sha256"]==[json.loads((OLD/"inputs.json").read_text())["../prec_213/ly_in.m"],MODEL]
    assert check["counts"]==dict(ly_p=1,ly_N=1,ly_good=678,ly_fibs=348,
                                 ly_G44=69*678,ly_Lfib=29*116,ly_Laur=29*45,ly_LaurHdr=29*45)
    data = {name:validate(name,json.loads((RESULTS/(name+".json")).read_text()),files)
            for name in PLAN}
    assert data["a672"]["label"]==data["a852"]["label"]==[1,0]
    assert data["b672"]["label"]==[0,244]
    assert data["a672"]["move"]!=data["a852"]["move"]
    assert data["a672"]["z"]==[x%673**672 for x in data["a852"]["z"]]
    for name,result in data.items():
        print(name,"setup",result["setup"],"stages",result["times"],"peak KiB",result["rss_kib"])
    print("All 51 coordinates match at 213 digits. Both pencils agree on 17 coordinates at 672 digits.")
    return data


def main(mode):
    host.REMOTE = REMOTE
    if mode=="prepare":
        files = package()
        RESULTS.mkdir(exist_ok=True)
        path = RESULTS/"inputs.json"
        if path.exists():
            assert path.read_bytes()==files["inputs.json"]
        else:
            path.write_bytes(files["inputs.json"])
        host.stage(files)
        print(host.remote("python3 -B -c 'from probe189 import *; verify_inputs(HERE); print(list(PLAN))'"))
    elif mode=="start":
        digest = sha256(package()["inputs.json"]).hexdigest()
        print(host.remote(f'test "$(sha256sum inputs.json | cut -d" " -f1)" = {digest} && free -h'))
        for name in PLAN:
            print(name,host.launch(["probe189.py",name],name+".log"),flush=True)
    elif mode=="status":
        print(status())
    elif mode=="model":
        model()
    elif mode=="fetch":
        fetch(package())
    elif mode=="verify":
        verify(package())
    else:
        raise SystemExit("prepare, model, start, status, fetch or verify")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main(sys.argv[1])
