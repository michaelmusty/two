"""Incremental D191 mirror on the Mac. Read-only on Chatelet."""
import argparse
import base64
import fcntl
from functools import lru_cache
from hashlib import sha256
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
import time

import backup189
import campaign191 as c
from chatelet191 import DEST, REMOTE, host, local, package

BACKUP = DEST/"backup"
OLD = host.RESULTS/"theta_d187/values.jsonl.gz"
RECEIPT = BACKUP/"mirror.json"
POLL = 300
INDEX = """
from campaign191 import *
out = dict(source=check_files(),runs={},finished={},utc=utc())
# Read the final marker first. If the last worker finishes mid-scan
# the following pass will pick up the closed archive and all proofs.
for name in ("warmup.json","batches.json","values.jsonl.gz"):
    if (HERE/name).exists():
        data = (HERE/name).read_bytes()
        out["finished"][name] = [len(data),sha256(data).hexdigest()]
for p in sorted((HERE/"runs").glob("*/meta.json")):
    run = p.parent
    meta = json.loads(p.read_text())
    assert meta["source"]==out["source"]
    proof = run/"verified.json"
    verified = json.loads(proof.read_text()) if proof.exists() else None
    path = run/"values.txt"
    data = path.read_bytes() if path.exists() else b""
    data = data[:data.rfind(b"\\n")+1]
    digest = sha256(data).hexdigest()
    if verified:
        assert digest==verified["sha256"]
    out["runs"][run.name] = [meta,len(data),digest,verified]
print(json.dumps(out))
"""


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@lru_cache(None)
def inputs():
    spec = DEST/"inputs.json"
    source = digest(spec)
    manifest = json.loads(spec.read_text())
    assert digest(OLD)==manifest[c.ARCHIVE]
    assert digest(DEST/"seeds.json")==manifest["seeds.json"]
    return source,c.reference(OLD)


def download(name,path,size,checksum):
    assert re.fullmatch(r"runs/\d\d_\d{3}_\d{3}_[a-f0-9]{10}/values.txt|warmup.json|batches.json|values.jsonl.gz",name)
    assert 0<=size<=110_000_000 and re.fullmatch(r"[a-f0-9]{64}",checksum)
    if path.exists() and digest(path)==checksum:
        return
    if path.exists() and not name.startswith("runs/"):
        raise ValueError(f"Refusing to replace {path}")
    # Only append the verified prefix of the live file. A new line written
    # between index and transfer is picked up on the next pass.
    tmp = path.with_suffix(".part")
    if name.startswith("runs/"):
        tmp.write_bytes(path.read_bytes() if path.exists() else b"")
    with tmp.open("ab") as f:
        while f.tell()<size:
            n = min(850000,size-f.tell())
            data = host.remote(f"dd if={name} bs=1M iflag=skip_bytes,count_bytes skip={f.tell()} "
                               f"count={n} status=none | base64 -w0")
            block = base64.b64decode(data.strip(),validate=True)
            if len(block)!=n:
                raise OSError("Short transfer for "+name)
            f.write(block)
        f.flush()
        os.fsync(f.fileno())
    assert tmp.stat().st_size==size and digest(tmp)==checksum,name
    tmp.replace(path)


def sync():
    source,expected = inputs()
    host.REMOTE = REMOTE
    if shutil.disk_usage(DEST).free<2*c.GIB:
        raise RuntimeError("Low disk space")
    info = json.loads(host.remote("python3 -B - <<'PYEND'\n"+INDEX+"\nPYEND"))
    assert info["source"]==source
    if RECEIPT.exists():
        previous = json.loads(RECEIPT.read_bytes())
        assert previous["source"]==source
        assert previous["runs"].keys()<=info["runs"].keys(), "remote runs missing, preserving mirror"
    for name,(meta,size,checksum,proof) in info["runs"].items():
        assert re.fullmatch(r"\d\d_\d{3}_\d{3}_[a-f0-9]{10}",name)
        assert meta["source"]==source
        run = BACKUP/"runs"/name
        run.mkdir(parents=True,exist_ok=True)
        if "archived_pid" in meta and (run/"meta.json").exists():
            prior = json.loads((run/"meta.json").read_text())
            if prior!=meta:
                assert meta==dict(prior,archived_pid=prior["pid"],pid=2147483647)
                tmp = run/"meta.tmp"
                tmp.write_text(json.dumps(meta,indent=2)+"\n")
                tmp.replace(run/"meta.json")
        c.save_once(run/"meta.json",meta)
        download(f"runs/{name}/values.txt",run/"values.txt",size,checksum)
        if proof:
            assert proof["sha256"]==checksum
            c.save_once(run/"verified.json",proof)
    for name,(size,checksum) in info["finished"].items():
        assert name in ("warmup.json","batches.json","values.jsonl.gz")
        download(name,DEST/name,size,checksum)
    done,manifest = c.inventory(expected,source,BACKUP,allow_live=True)
    closed = sum(r["count"] for r in manifest if "verified" in r)
    assert len(manifest)==len(info["runs"])
    free = shutil.disk_usage(DEST).free
    info.update(records=len(done),closed=closed,free_bytes=free)
    # Retain the last successful inventory even if the next sync loses its
    # connection after copying some longer files. Every older prefix remains.
    tmp = RECEIPT.with_suffix(".tmp")
    with tmp.open("w") as f:
        json.dump(info,f,indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(RECEIPT)
    print(info["utc"],len(done),"distinct checked, including 2 pilots,",closed,"in closed batches,",
          round(free/c.GIB,2),"GiB free locally",flush=True)
    if "batches.json" in info["finished"]:
        report = json.loads((DEST/"batches.json").read_text())
        assert report["source"]==source and report["records"]==len(done)==3855
        assert report["batches"]==manifest
        assert digest(DEST/"values.jsonl.gz")==report["sha256"]
        print("Full archive and batch manifest mirrored.",flush=True)
        return True
    return False


def restore_runs(target,info):
    """Use the last complete transfer, even during an interrupted append."""
    for name,(meta,size,checksum,proof) in info["runs"].items():
        assert re.fullmatch(r"\d\d_\d{3}_\d{3}_[a-f0-9]{10}",name)
        assert meta["source"]==info["source"]
        with (BACKUP/"runs"/name/"values.txt").open("rb") as f:
            data = f.read(size)
        assert len(data)==size and sha256(data).hexdigest()==checksum,name
        run = target/"runs"/name
        run.mkdir(parents=True)
        if proof:
            assert proof["sha256"]==checksum
            c.save_once(run/"verified.json",proof)
        else:
            meta = dict(meta,archived_pid=meta.get("archived_pid",meta["pid"]),pid=2147483647)
        c.save_once(run/"meta.json",meta)
        (run/"values.txt").write_bytes(data)


def restore(root):
    if shutil.disk_usage(DEST).free<2*c.GIB:
        raise RuntimeError("Low disk space for a fresh restore")
    files = package()
    local(files)
    backup189.restore(root)
    target = root/"pivot_lift"/Path(REMOTE).name
    target.mkdir()
    for name,data in files.items():
        (target/name).write_bytes(data)
    (target/c.ARCHIVE).parent.mkdir(exist_ok=True)
    shutil.copyfile(OLD,target/c.ARCHIVE)
    source = c.check_files(target)
    expected = c.reference(target/c.ARCHIVE)
    info = json.loads(RECEIPT.read_bytes())
    assert info["source"]==source
    restore_runs(target,info)
    done,manifest = c.inventory(expected,source,target)
    assert len(done)==info["records"]
    if (DEST/"warmup.json").exists() and c.FIRST<=done.keys():
        shutil.copyfile(DEST/"warmup.json",target/"warmup.json")
    print("D191 release and",len(done),"distinct records restored.",flush=True)
    if len(done)==3855:
        c.assemble(done,manifest,source,target)
        if (DEST/"batches.json").exists():
            assert json.loads((DEST/"batches.json").read_text())["plain_sha256"]==json.loads(
                (target/"batches.json").read_text())["plain_sha256"]
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action",choices=["sync","watch","check","restore"])
    ap.add_argument("--to",type=Path)
    args = ap.parse_args()
    if args.action=="restore":
        if not args.to:
            ap.error("restore requires --to NEW_DIRECTORY")
        restore(args.to)
        return
    if args.action=="check":
        with TemporaryDirectory() as tmp:
            restore(Path(tmp)/"replay")
        return
    BACKUP.mkdir(exist_ok=True)
    lock = (BACKUP/"watch.lock").open("a")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    lock.seek(0)
    lock.truncate()
    print(os.getpid(),file=lock,flush=True)
    c.save_once(BACKUP/"seeds.json",json.loads((DEST/"seeds.json").read_text()))
    if args.action=="sync":
        sync()
        return
    print(c.utc(),"watcher",os.getpid(),flush=True)
    while True:
        try:
            if sync():
                return
        except (OSError,RuntimeError,HTTPException,json.JSONDecodeError) as exc:
            print(c.utc(),type(exc).__name__,str(exc)[:250],flush=True)
            time.sleep(60)
        else:
            time.sleep(POLL)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
