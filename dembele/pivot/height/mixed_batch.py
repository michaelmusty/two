"""Compute AA, CC and AC at 673 in restartable batches on Châtelet."""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess

from mixed_y import PIVOT, build
from trace187 import label, PHI
from worker187 import size


def source():
    """Keep the D186 determinant checks and evaluate three functions at once."""
    src = build()
    part = (PIVOT / "theta/52_Y_orbits.m").read_text()
    head = src[:src.index('body := Read(')]
    read = part[part.index('body := Read('):part.index('for rec in recs do')]
    return head + read + r"""
first := StringToInteger(GetEnv("FIRST"));
last := StringToInteger(GetEnv("LAST"));
assert 1 le first and first le last and last le #recs;
for i in [first..last] do
    rec := recs[i];
    co := Matrix(K,[[DecKE(c) : c in rec[3][j]] : j in [1,2,4]]);
    gv := co*YK;
    values := Mixed(gv[1],gv[2],gv[3]);
    printf "TRIPLE|%o|%o|%o",i,rec[1],rec[2];
    for x in values do printf "|%o",[Integers()!c : c in Eltseq(x)]; end for;
    printf "\n";
end for;
print "DONE|MIXED_BATCH";
quit;
"""


def chunks():
    for start in range(1, 257, 16):
        for k in range(16):
            if start <= size(k):
                yield k, start, min(start+15, size(k))


def check(records, key):
    k, first, last = key
    assert len(records) == last-first+1
    for j, (a, b, vs) in enumerate(records, first):
        assert [a, b] == label(k, j)
        assert len(vs) == 3
        for v in vs:
            assert len(v) == 17 and all(type(c) is int and 0 <= c < 673 for c in v)


def hashes():
    results = PIVOT / "results"
    text = (results / "height/functions17/ymodel.sha256").read_text()
    text2 = (results / "enumeration673_log.txt").read_text()
    out = {name: digest for digest, name in (row.split() for row in text.splitlines())}
    for k in range(16):
        path = f"../../pivot_tors/vb_{k}.txt"
        digest, = re.findall(r"^([a-f0-9]{64})  vb_"+str(k)+r"\.txt$", text2, re.M)
        assert out.get(path, digest) == digest
        out[path] = digest
    assert len(out) == 19
    return out


def run(model, dest, jobs):
    import fcntl
    dest.mkdir(exist_ok=True, parents=True)
    lock = (dest / "batch.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    program = source().encode()
    inputs = hashes()
    for name, digest in inputs.items():
        assert sha256((model/name).read_bytes()).hexdigest() == digest, name
    meta = dict(source=sha256(program).hexdigest(), inputs=inputs)
    manifest = dest / "inputs.json"
    if manifest.exists():
        assert json.loads(manifest.read_text()) == meta
    else:
        with manifest.open("x") as f:
            json.dump(meta, f, indent=2, sort_keys=True)
            f.write("\n")
    print("Checked model and 16 input files", meta["source"], flush=True)

    def batch(key):
        k, lo, hi = key
        path = dest / f"part-{k:02}-{lo:03}.json"
        if path.exists():
            data = json.loads(path.read_text())
            check(data, key)
            return len(data)
        env = dict(os.environ, VB=f"../../pivot_tors/vb_{k}.txt", FIRST=str(lo), LAST=str(hi))
        proc = subprocess.run(["magma", "-b"], input=program, env=env, cwd=model,
                              capture_output=True, timeout=900)
        text = proc.stdout.decode()
        if proc.returncode or proc.stderr or not text.rstrip().endswith("DONE|MIXED_BATCH"):
            raise RuntimeError(key, text[-650:], proc.stderr[-300:])
        assert "MIXED|zero passed" in text
        assert ast.literal_eval(text.split("S52|modulus ", 1)[1].splitlines()[0]) == PHI
        data = []
        for row in text.splitlines():
            if row.startswith("TRIPLE|"):
                _, j, a, b, *vs = row.split("|")
                assert int(j) == lo+len(data)
                data.append([int(a), int(b), [ast.literal_eval(v) for v in vs]])
        check(data, key)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, separators=(",", ":")) + "\n")
        tmp.replace(path)
        return len(data)

    total = 0
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        pending = {pool.submit(batch, key): key for key in chunks()}
        try:
            for future in as_completed(pending):
                total += future.result()
                print("Saved", pending[future], "total", total, flush=True)
        except BaseException:
            for future in pending:
                future.cancel()
            raise
    assert total == 3855
    print("DONE|3855", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("model", type=Path)
    ap.add_argument("dest", type=Path)
    ap.add_argument("--jobs", type=int, choices=range(1, 17), default=16)
    args = ap.parse_args()
    run(args.model.resolve(), args.dest.resolve(), args.jobs)
