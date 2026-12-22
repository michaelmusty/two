"""Copy checked CC records from Châtelet, or unpack them into a fresh CC stage."""

import argparse
import base64
import fcntl
import gzip
import json
import os
import re
import sys
import time
from hashlib import sha256
from pathlib import Path

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT.parents[1]))
REMOTE = "two_remote_magma/pivot_lift/theta_ac112"
RELEASE = "09aba9713851442d562debd999696f747ff8e67c4b7aa71f4c936bcbc3b2c68a"
NAME = r"[0-9]{2}_[0-9]{3}_[0-9]{3}_[a-f0-9]{10}"
# Run these checks remotely. Limit each response for the CoCalc project API.
READ = r"""
from worker187 import *
import base64, gzip
assert sha256(Path("inputs.json").read_bytes()).hexdigest()==release
source=check_files()
expected=json.loads(Path("expected.json").read_text())
seen=set()
payload={}
remaining=112
for path in sorted(Path('runs').glob('*/meta.json')):
    run=path.parent
    meta=json.loads(path.read_text())
    assert meta['source']==source
    values=run/"values.txt"
    if not values.exists():
        continue
    lines=[]
    for raw in values.read_bytes().splitlines(keepends=True):
        if not raw.endswith(b'\n'):
            break
        if not raw.strip():
            continue
        v=parse(raw.decode(),meta["k"],expected)
        assert v["i"]==meta["lo"]+len(lines) and v["i"]<=meta["hi"]
        lines.append(raw)
        seen.add((meta["k"],v["i"]))
    if not lines:
        continue
    text=b''.join(lines)
    verified=(run/"verified.json").exists()
    if verified:
        check=json.loads((run/"verified.json").read_text())
        if check["count"]!=len(lines):
            # The batch closed during the read. Take this prefix for now.
            verified=False
        else:
            assert check["sha256"]==sha256(text).hexdigest()
    state=[len(lines),int(verified),sha256(text).hexdigest()]
    if known.get(run.name)==state or remaining<len(lines):
        continue
    receipts={}
    if verified:
        receipts={f:(run/f).read_text() for f in ("exit.json","verified.json")}
    payload[run.name]=[state,meta,text.decode(),receipts]
    remaining-=len(lines)
data=gzip.compress(json.dumps(payload).encode(),compresslevel=1,mtime=0)
print(len(seen),int(Path("values.jsonl.gz").exists()),sha256(data).hexdigest())
print(base64.b64encode(data).decode())
"""


def inspect(path):
    assert re.fullmatch(NAME + r"\.json\.gz", path.name)
    digest, record = json.loads(gzip.decompress(path.read_bytes()))
    assert sha256(json.dumps(record).encode()).hexdigest() == digest
    state, meta, text, receipts = record
    assert state == [len(text.splitlines()), int(bool(receipts)), sha256(text.encode()).hexdigest()]
    assert meta["lo"] + state[0] - 1 <= meta["hi"]
    if receipts:
        assert set(receipts) == {"exit.json", "verified.json"}
        assert json.loads(receipts["verified.json"]) == {"sha256": state[2], "count": state[0]}
    return record


def sync(dest):
    from remote_magma.cocalc import env, rexec

    known = {p.name[:-8]: inspect(p)[0] for p in dest.glob("*.json.gz")}
    code = "release=" + repr(RELEASE) + "\nknown=" + repr(known) + "\n" + READ
    r = rexec(env(), "cd " + REMOTE + " && python3 -B - <<'PYEND'\n" + code + "\nPYEND")
    if r.get("exit_code") != 0:
        raise RuntimeError(str(r.get("stderr", ""))[-400:])
    header, body = r["stdout"].splitlines()
    count, complete, digest = header.split()
    raw = base64.b64decode(body, validate=True)
    assert sha256(raw).hexdigest() == digest
    files = json.loads(gzip.decompress(raw))
    for name, record in files.items():
        assert re.fullmatch(NAME, name)
        out = dest / (name + ".json.gz")
        if out.exists():
            old, meta, text, _ = inspect(out)
            assert record[1] == meta and record[2].startswith(text) and record[0][1] >= old[1]
        obj = [sha256(json.dumps(record).encode()).hexdigest(), record]
        tmp = out.with_suffix(".new")
        tmp.write_bytes(gzip.compress(json.dumps(obj).encode(), mtime=0))
        os.replace(tmp, out)
        assert inspect(out) == record
    here = set()
    for path in dest.glob("*.json.gz"):
        state, meta, _, _ = inspect(path)
        here.update((meta["k"], meta["lo"] + i) for i in range(state[0]))
    print(
        time.strftime("%FT%TZ", time.gmtime()),
        "remote",
        count,
        "copied",
        len(here),
        "updated batches",
        len(files),
        flush=True,
    )
    return complete == "1" and len(here) == 3855, len(here) < int(count)


def restore(dest, stage):
    assert sha256((stage / "inputs.json").read_bytes()).hexdigest() == RELEASE
    sys.path.insert(0, str(stage))
    from campaign import check_files, inventory

    source = check_files()
    expected = json.loads((stage / "expected.json").read_text())
    folder = stage / "runs"
    folder.mkdir()
    for path in sorted(dest.glob("*.json.gz")):
        _state, meta, values, receipts = inspect(path)
        run = folder / path.name[:-8]
        run.mkdir()
        meta.update(archived_pid=meta["pid"], pid=2147483647)
        (run / "meta.json").write_text(json.dumps(meta))
        (run / "values.txt").write_text(values)
        for key, body in receipts.items():
            (run / key).write_text(body)
    done, manifest = inventory(expected, source)
    assert any(x["verified"] and x["meta"]["group"] == "pilot" for x in manifest)
    print("Restored and verified", len(done), "unique CC records")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("destination", type=Path)
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--watch", action="store_true")
    group.add_argument("--restore", type=Path)
    args = ap.parse_args()
    if args.restore:
        restore(args.destination, args.restore.resolve())
        sys.exit()
    os.umask(0o077)
    dest = args.destination.resolve()
    dest.mkdir(exist_ok=True, parents=True)
    lock = (dest / "backup.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    while True:
        try:
            complete, more = sync(dest)
            if complete or (not args.watch and not more):
                break
            time.sleep(2 if more else 240)
        except (OSError, RuntimeError) as exc:
            if not args.watch:
                raise
            print("Transfer failed, retrying in four minutes", type(exc).__name__, flush=True)
            time.sleep(240)
