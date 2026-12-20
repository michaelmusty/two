"""Time the lower degree target on the D189 control. Isolate the two changes."""
from hashlib import sha256
import json
import sys

from build import replace_once
import pilot189 as prior
from pilot189 import HERE, host, validate

PLAN = {"a512":(512,64,0,1,False)}
REMOTE = "two_remote_magma/pivot_lift/theta_d190"
RESULTS = host.RESULTS/"theta_d190"


def package():
    files = prior.package()
    manifest = json.loads(files.pop("inputs.json"))
    worker = files["probe189.py"].decode()
    files["probe189.py"] = (worker[:worker.index("PLAN = ")]+"PLAN = "+repr(PLAN)+
                            worker[worker.index("\n\n\ndef verify_inputs"):]).encode()
    update,correction = (HERE/"56_Y_precision.m").read_text().split("// INSERT_CORRECTIONS\n")
    lib = (HERE.parent/"padic_lib.m").read_text()
    points = (HERE.parent/"padic_points.m").read_text()
    for name,data in (("padic_lib.m",lib),("padic_points.m",points)):
        assert sha256(data.encode()).hexdigest()==manifest["../prec_852/"+name]
    files["fast_lib.m"] = (lib[:lib.index("function InvN(A)")]+update+
                            lib[lib.index("// Left kernel"):]).encode()

    def with_lib(src):
        return replace_once(src,'load "padic_lib.m";','load "../theta_d190/fast_lib.m";')

    files["fast_points.m"] = with_lib(points).encode()
    pilot = replace_once(with_lib(files["pilot.m"].decode()),'load "padic_points.m";',
                         'load "../theta_d190/fast_points.m";')
    start = pilot.index("    for it in [1..(N div M0) + 3] do")
    end = pilot.index("    assert WIsZero(XRes(x, DN));",start)
    files["pilot.m"] = (pilot[:start]+correction+pilot[end:]).encode()
    manifest.update({name:sha256(data).hexdigest() for name,data in files.items()})
    files["inputs.json"] = (json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
    return files


def verify():
    files = package()
    assert files["inputs.json"]==(RESULTS/"inputs.json").read_bytes()
    now = validate("a512",json.loads((RESULTS/"a512.json").read_text()),files,PLAN)
    previous = prior.verify(prior.package())
    for tag in ("a672","a852"):
        test = previous[tag]
        assert now["label"]==test["label"]==[1,0]
        assert now["z"]==[x%673**512 for x in test["z"]]
    print("a512 setup",now["setup"],"stages",now["times"],"peak KiB",now["rss_kib"])
    print("The control agrees at 512 digits with both D189 runs and at 213 digits with D187.")
    return dict(previous,a512=now)


def main(mode):
    host.REMOTE = REMOTE
    if mode=="prepare":
        files = package()
        RESULTS.mkdir(exist_ok=True)
        path = RESULTS/"inputs.json"
        if not path.exists():
            path.write_bytes(files["inputs.json"])
        assert path.read_bytes()==files["inputs.json"]
        host.stage(files)
        print(host.remote("python3 -B -c 'from probe189 import *; verify_inputs(HERE); print(PLAN)'"))
    elif mode=="start":
        digest = sha256(package()["inputs.json"]).hexdigest()
        print(host.remote(f'test "$(sha256sum inputs.json | cut -d" " -f1)" = {digest} && free -h'))
        print(host.launch(["probe189.py","a512"],"a512.log"))
    elif mode=="status":
        print(prior.status(PLAN))
    elif mode=="fetch":
        prior.fetch(package(),PLAN,RESULTS)
    elif mode=="verify":
        verify()
    else:
        raise SystemExit("prepare, start, status, fetch or verify")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main(sys.argv[1])
