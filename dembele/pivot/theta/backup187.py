"""Back up validated D187 records and the remote-only Magma inputs."""
import argparse
import base64
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
import time
from tempfile import TemporaryDirectory

from chatelet187 import RESULTS, campaign_package, expected_data, remote
from worker187 import read_batch

DEST = RESULTS/"theta_d187"/"backup"
# Copy only complete rows. The live worker can continue appending to its file.
SNAP = """
from worker187 import *
import gzip
source = check_files()
expected = json.loads((HERE/'expected.json').read_text())
records = set()
batches = []
for p in sorted((HERE/'runs').glob('*/meta.json')):
    run = p.parent
    m = json.loads(p.read_text())
    assert m['source']==source
    if not (run/'values.txt').exists():
        continue
    data = (run/'values.txt').read_bytes()
    lines = data.splitlines(keepends=True)
    valid = []
    for line in lines:
        if not line.endswith(b'\\n'):
            break
        if not line.strip():
            continue
        r = parse(line.decode(),m['k'],expected)
        assert r['i']==m['lo']+len(valid) and r['i']<=m['hi']
        records.add((m['k'],r['i']))
        valid.append(line.decode())
    if valid:
        batches.append([run.name,m,''.join(valid)])
stamp = time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())
out = HERE/f'snapshot-{stamp}-{len(records)}.json.gz'
with gzip.open(out,'xt',compresslevel=3) as f:
    json.dump({'batches':batches,'count':len(records),'utc':stamp},f)
print(out.name,sha256(out.read_bytes()).hexdigest(),out.stat().st_size)
"""
INPUTS = """
from worker187 import *
import gzip
check_files()
paths = json.loads((HERE/'inputs.json').read_text())
files = {Path(name).name:(HERE/name).read_text() for name in paths
         if '/vb_' in name or name.endswith(('/ly_in.m','/ymodel_in.m'))}
assert len(files)==18
out = HERE/'inputs-213.json.gz'
if not out.exists():
    tmp = out.with_suffix('.part')
    with gzip.open(tmp,'wt',compresslevel=3) as f:
        json.dump(files,f)
    tmp.rename(out)
print(out.name,sha256(out.read_bytes()).hexdigest(),out.stat().st_size)
"""


def download(code):
    name,digest,nbytes = remote("python3 -B - <<'PYEND'\n"+code+"\nPYEND").split()
    assert re.fullmatch(r"[a-zA-Z0-9-]+\.json\.gz",name) and len(digest)==64
    nbytes = int(nbytes)
    print(name,nbytes,digest,flush=True)
    DEST.mkdir(exist_ok=True)
    dest = DEST/name
    if not dest.exists():
        temp = dest.with_suffix(".part")
        with temp.open("ab") as f:
            while f.tell()<nbytes:
                count = min(850000,nbytes-f.tell())
                cmd = f"dd if={name} bs=1M iflag=skip_bytes,count_bytes skip={f.tell()} count={count} status=none | base64 -w0"
                for attempt in range(3):
                    try:
                        b = base64.b64decode(remote(cmd).strip(),validate=True)
                        if len(b)!=count:
                            raise ValueError("short block")
                        break
                    except Exception:
                        if attempt==2:
                            raise
                        time.sleep(1)
                f.write(b)
        assert sha256(temp.read_bytes()).hexdigest()==digest
        temp.rename(dest)
    assert sha256(dest.read_bytes()).hexdigest()==digest
    return dest


def restore(snapshot,inputs,root):
    """Recreate the layout in a new, empty location. No Magma processes start."""
    root.mkdir(parents=True,exist_ok=False)
    run_dir = root/"pivot_lift/theta_d187"
    run_dir.mkdir(parents=True)
    files = campaign_package()
    for name,blob in files.items():
        (run_dir/name).write_bytes(blob)
    if inputs:
        payload = json.loads(gzip.decompress(inputs.read_bytes()))
        assert len(payload)==18
        for name,digest in json.loads(files["inputs.json"]).items():
            if name.startswith("../"):
                dest = run_dir/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                if dest.name in payload:
                    dest.write_text(payload[dest.name])
                else:
                    dest.write_bytes((RESULTS.parent/dest.name).read_bytes())
            assert sha256((run_dir/name).read_bytes()).hexdigest()==digest
        print("Verified all input hashes in a clean directory.",flush=True)
    if snapshot:
        payload = json.loads(gzip.decompress(snapshot.read_bytes()))
        expected = expected_data()
        pilots = {row[0]:row for row in json.loads((DEST.parent/"pilots.json").read_text())}
        seen = {}
        for name,meta,text in payload["batches"]:
            assert re.fullmatch(r"\d\d_\d{3}_\d{3}_[a-f0-9]{10}",name)
            assert meta["source"]==sha256(files["batch.m"]).hexdigest()
            run = run_dir/"runs"/name
            run.mkdir(parents=True)
            meta.update({"archived_pid":meta["pid"],"pid":2147483647})
            (run/"meta.json").write_text(json.dumps(meta))
            (run/"values.txt").write_text(text)
            rows = read_batch(run,expected,finished=False)
            for row in rows:
                key = row["k"],row["i"]
                assert key not in seen or row["z"]==seen[key]
                seen[key]=row["z"]
            if name in pilots:
                # The controller requires the original successful moved-pencil
                # test. Preserve both pilot receipts only for byte-equal records.
                _,old,status,verified,log,values=pilots.pop(name)
                assert text==values and meta["archived_pid"]==old["pid"]
                assert verified["sha256"]==sha256(text.encode()).hexdigest()
                (run/"exit.json").write_text(json.dumps(status))
                (run/"verified.json").write_text(json.dumps(verified))
                (run/"log.txt").write_text(log)
                assert read_batch(run,expected,finished=True)==rows
        assert not pilots
        assert len(seen)==payload["count"]
        print(payload["utc"],len(seen),"unique checked records restored.",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=["snapshot","inputs","check","restore"])
    ap.add_argument("--to",type=Path)
    args=ap.parse_args()
    if args.mode=="snapshot":
        snapshot,inputs=download(SNAP),None
    elif args.mode=="inputs":
        snapshot,inputs=None,download(INPUTS)
    else:
        snapshot=max(DEST.glob("snapshot-*.json.gz"))
        inputs=DEST/"inputs-213.json.gz"
    if args.mode=="restore":
        if not args.to:
            ap.error("restore requires --to NEW_DIRECTORY")
        restore(snapshot,inputs,args.to)
    else:
        with TemporaryDirectory() as tmp:
            restore(snapshot,inputs,Path(tmp)/"replay")
