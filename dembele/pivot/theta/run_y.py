"""Run the genus-64 tests on Chatelet's archived inputs."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import re
import sys

from build import ROOT, build_y

sys.path.insert(0, str(ROOT.parents[1]))
from remote_magma.cocalc import env, rexec


def run(shard, save, pairing=False, lift=None):
    batch = shard is not None
    source = build_y(batch, pairing, lift)
    name = "weil_y673_d186.txt" if not batch else f"weil_y673_{shard:02d}.txt"
    if pairing:
        name = "weil_pairing673_d186.txt"
    if lift:
        name = f"weil_y_lift_{lift}.txt"
    dest = ROOT / "results" / name
    if save and dest.exists():
        raise FileExistsError(dest)
    vb = f"vb_{shard if batch else 0}.txt"
    log = (ROOT / "results/enumeration673_log.txt").read_text()
    digest = re.findall(r"^([a-f0-9]{64})  "+re.escape(vb)+"$",log,re.M)
    assert len(digest)==1
    path = "../../pivot_tors/"+vb
    model = max(5,lift or 1)
    hashes = {
        "exact_lists.m": sha256((ROOT / "exact_lists.m").read_bytes()).hexdigest(),
        "ymodel_in.m": "64a41fa54c3f9662b56bc34db31f604bcb4a0820ec1416748dd01397e30de325",
        "ly_in.m": {
            5: "550c3b8125903a6a4d05f6ee8bcc70bd620fe5b9dabe723d0ed70bd004277066",
            32: "be539b595d67fab0cab1ecdda95318584342642a23cca863b05c2a73ce328f52",
            213: "5d479b3a864e6089a8fe8d9a88480d68246a5b4f8b514250dfed0bff4115778f",
        }[model],
        path: digest[0],
    }
    if pairing:
        hashes["../../pivot_tors/vb_15.txt"] = re.search(
            r"^([a-f0-9]{64})  vb_15\.txt$",log,re.M)[1]
    if lift:
        for lib in ["padic_lib.m","witt_lib.m","padic_points.m"]:
            hashes[lib] = sha256((ROOT/lib).read_bytes()).hexdigest()
    checks = "".join(f"{h}  {path}\n" for path,h in hashes.items())
    data = base64.b64encode(source).decode("ascii")
    command = (f"cd two_remote_magma/pivot_lift/prec_{model} && "
               f"printf '%s' '{checks}' | sha256sum -c - && "
               f"printf '%s' '{data}' | base64 -d | VB={path} PREC={lift or 1} FIRST=1 LAST=1 /usr/local/bin/magma -b")
    tag = "INPUT " + sha256(source).hexdigest()
    print(name, tag, flush=True)
    try:
        result = rexec(env(), command, timeout=1200)
    except RuntimeError as exc:
        raise SystemExit("Remote job failed: "+str(exc)[-180:]) from None
    out = result.get("stdout","")
    done = "DONE|52_Y_ORBITS" if batch else "DONE|51_Y_WEIL"
    if pairing:
        done = "DONE|53_Y_PAIRING"
    if lift:
        done = "DONE|54_Y_LIFT"
    ok = not result.get("exit_code") and out.rstrip().endswith(done)
    if batch and ok:
        assert out.count("VALUE|673|") == (15 if shard == 15 else 256)
        print(name, out.splitlines()[-2], flush=True)
    else:
        print(out[-2400:], end="")
    if result.get("stderr"):
        print(result["stderr"], file=sys.stderr)
    if not ok:
        raise SystemExit(1)
    if save:
        with dest.open("x") as log:
            log.write(tag+"\n"+out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--shards", type=int, choices=range(16), nargs="+")
    mode.add_argument("--pairing", action="store_true")
    mode.add_argument("--lift", type=int, choices=[2,5,32,213])
    args = ap.parse_args()
    if args.shards:
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(lambda i: run(i, args.save), sorted(set(args.shards),reverse=True)))
    else:
        run(None,args.save,args.pairing,args.lift)


if __name__ == "__main__":
    main()
