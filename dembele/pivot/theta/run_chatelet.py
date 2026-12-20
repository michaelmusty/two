"""Synchronous, read-only Magma run on the existing C16 input files."""
import argparse
import base64
import hashlib
import sys

from build import ROOT, build

sys.path.insert(0, str(ROOT.parents[1]))
from remote_magma.cocalc import env, rexec


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("precision", type=int)
    parser.add_argument("first", type=int)
    parser.add_argument("last", type=int)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    n, i, j = args.precision, args.first, args.last
    if not (1 <= n <= 1024 and 1 <= i <= j <= 30):
        parser.error("Invalid precision or range")
    source = build().replace('Read("results/', 'Read("c16/')
    paths = ["exact_lists.m", "padic_lib.m", "results/c16_N1.m", "results/c16_N2.m"]
    hashes = [hashlib.sha256((ROOT / path).read_bytes()).hexdigest() for path in paths]
    checks = "".join(h+"  "+p.replace("results/", "c16/")+"\n" for h,p in zip(hashes,paths))
    data = base64.b64encode(source.encode()).decode("ascii")
    command = ("cd two_remote_magma/pivot_lift && "
               f"printf '%s' '{checks}' | sha256sum -c - && "
               f"printf '%s' '{data}' | base64 -d | "
               f"PREC={n} FIRST={i} LAST={j} VERIFY={int(args.verify)} /usr/local/bin/magma -b")
    tag = f"INPUT {hashlib.sha256(source.encode()).hexdigest()} {n} {i} {j} {args.verify}"
    print(tag, flush=True)
    try:
        result = rexec(env(), command, timeout=2400)
    except RuntimeError as exc:
        raise SystemExit("Remote job failed: "+str(exc)[-180:]) from None
    out = result.get("stdout","")
    if args.save and "DONE|50_C_WEIL" in out:
        dest = ROOT / "results" / f"weil_{n}_{i}_{j}.txt"
        with dest.open("x") as log:
            log.write(tag+"\n"+out)
        print(dest)
        print(out.splitlines()[-3], flush=True)
    else:
        print(out, end="")
    if result.get("stderr"):
        print(result["stderr"], file=sys.stderr)
    if result.get("exit_code") or "DONE|50_C_WEIL" not in out:
        raise SystemExit(1)


if __name__=="__main__":
    main()
