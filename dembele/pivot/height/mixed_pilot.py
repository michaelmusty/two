"""Compare the CC and symmetric-square runs before staging the 112-digit lift."""

import argparse
import ast
import json
import os
import subprocess
import tempfile
from hashlib import sha256
from pathlib import Path

from mixed_coordinates import PIVOT, N, P, inputs, label, mul, product
from mixed_lift import ratio, single

FILE = PIVOT / "results/height/mixed112/pilot.json"
# source, precision, shard, first record, last record, alternate pencil
PLAN = {
    "cc8": ("single", 8, 0, 1, 2, 1),
    "r8": ("ratio", 8, 0, 1, 2, 0),
    "cc112b": ("single", N, 0, 1, 1, 0),
    "r112": ("ratio", N, 0, 1, 1, 1),
    "cc112move": ("single", N, 0, 1, 2, 1),
    "cc112end": ("single", N, 15, 15, 15, 0),
    "ratio112end": ("ratio", N, 15, 15, 15, 0),
}


def sources():
    return {"single": single(), "ratio": ratio()}


def compute(model, folder):
    programs = sources()
    info = json.loads((PIVOT / "results/theta_d187/inputs.json").read_text())
    for name, digest in info.items():
        if name.startswith("../"):
            assert sha256((model / name).read_bytes()).hexdigest() == digest, name
    for key, (kind, n, k, lo, hi, move) in PLAN.items():
        dest = folder / key
        dest.mkdir()
        env = dict(
            os.environ,
            PREC=str(n),
            M0="16",
            VB=f"../../pivot_tors/vb_{k}.txt",
            FIRST=str(lo),
            LAST=str(hi),
            MOVE=str(move),
            OUT=str(dest / "out"),
        )
        with (dest / "log").open("xb") as f:
            proc = subprocess.run(
                ["magma", "-b"],
                input=programs[kind].encode(),
                cwd=model,
                env=env,
                stdout=f,
                stderr=subprocess.STDOUT,
                check=True,
            )
        (dest / "rc").write_text(str(proc.returncode) + "\n")


def collect(folder):
    records = {}
    for key, (kind, n, k, lo, hi, move) in PLAN.items():
        d = folder / key
        end = "DONE|55_Y_BATCH" if kind == "single" else "DONE|RATIO"
        assert (d / "log").read_text().rstrip().endswith(end) and int((d / "rc").read_text()) == 0
        rows = []
        for i, line in enumerate((d / "out").read_text().splitlines(), lo):
            tag, prec, index, a, b, *stats, s = line.split("|")
            assert tag == ("V" if kind == "single" else "R")
            assert [int(prec), int(index), int(a), int(b)] == [n, i, *label(k, i)]
            if tag == "V":
                assert move * (i == lo) <= int(stats[0]) <= 6
            rows.append(ast.literal_eval(s))
        assert len(rows) == hi - lo + 1
        records[key] = rows
    return records


def check(records):
    aa, base = inputs()
    assert set(records) == set(PLAN)
    found = {}
    for key, (kind, n, k, lo, hi, move) in PLAN.items():
        assert len(records[key]) == hi - lo + 1
        for i, v in enumerate(records[key], lo):
            pt = tuple(label(k, i))
            mod = P**n
            assert len(v) == 17 and all(type(c) is int and 0 <= c < mod for c in v)
            if kind == "ratio":
                ac = mul(aa[pt], v, mod)
                cc = mul(ac, v, mod)
            else:
                cc = v
                ac = product(aa[pt], cc, base[pt][2], n)
            assert [x % P for x in cc] == base[pt][1] and [x % P for x in ac] == base[pt][2]
            assert mul(aa[pt], cc, mod) == mul(ac, ac, mod)
            found.setdefault(pt, []).append((n, cc, ac, kind))
    for pt, tests in found.items():
        _, y, z, _ = max(tests)
        for n, cc, ac, kind in tests:
            assert [x % P**n for x in y] == cc and [x % P**n for x in z] == ac
        print("Label", pt, "agrees for", [(kind, n) for n, cc, ac, kind in tests])
    return records["cc112b"][0]


def verified():
    obj = json.loads(FILE.read_text())
    assert obj["source"] == {k: sha256(s.encode()).hexdigest() for k, s in sources().items()}
    return check(obj["records"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--collect", type=Path)
    g.add_argument("--model", type=Path)
    args = ap.parse_args()
    if args.collect:
        data = collect(args.collect)
        check(data)
        obj = {
            "source": {k: sha256(s.encode()).hexdigest() for k, s in sources().items()},
            "records": data,
        }
        FILE.parent.mkdir(parents=True, exist_ok=True)
        with FILE.open("x") as f:
            json.dump(obj, f, indent=2, sort_keys=True)
            f.write("\n")
    elif args.model:
        with tempfile.TemporaryDirectory() as tmp:
            compute(args.model.resolve(), Path(tmp))
            assert collect(Path(tmp)) == json.loads(FILE.read_text())["records"]
        verified()
    else:
        verified()
