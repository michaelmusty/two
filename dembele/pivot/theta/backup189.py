"""Protect the only new model input for the precision pilots. Never start Magma."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import backup187
import model189
import pilot189 as original
import pilot190 as fast
from probe189 import verify_inputs

DEST = original.RESULTS/"backup"
NAME = "model-852.json.gz"
EARLIER = original.OLD/"backup/inputs-213.json.gz"
FETCH = """
from probe189 import *
import gzip
verify_inputs(HERE)
out = HERE/"model-852.json.gz"
if not out.exists():
    tmp = out.with_suffix(".part")
    with gzip.GzipFile(filename=str(tmp),mode="xb",compresslevel=3,mtime=0) as f:
        f.write(json.dumps({"ly_in.m":(HERE.parent/"prec_852/ly_in.m").read_text()}).encode())
    tmp.rename(out)
print(out.name,sha256(out.read_bytes()).hexdigest(),out.stat().st_size)
"""


def fetch():
    original.host.REMOTE = original.REMOTE
    backup187.DEST = DEST
    path = backup187.download(FETCH)
    assert path==DEST/NAME
    line = sha256(path.read_bytes()).hexdigest()+"  backup/"+NAME+"\n"
    digest = DEST.parent/"backup.sha256"
    if not digest.exists():
        digest.write_text(line)
    assert digest.read_text()==line


def restore(root):
    assert sha256(EARLIER.read_bytes()).hexdigest()+"  backup/"+EARLIER.name in (
        original.OLD/"backup.sha256").read_text().splitlines()
    model = DEST/NAME
    assert sha256(model.read_bytes()).hexdigest()+"  backup/"+NAME==(
        DEST.parent/"backup.sha256").read_text().strip()
    root.mkdir(parents=True,exist_ok=False)
    lift = root/"pivot_lift"
    prec = lift/"prec_852"
    prec.mkdir(parents=True)
    with gzip.open(model,"rt") as g:
        payload = json.load(g)
    assert list(payload)==["ly_in.m"]
    (prec/"ly_in.m").write_text(payload.pop("ly_in.m"))
    assert sha256((prec/"ly_in.m").read_bytes()).hexdigest()==original.MODEL
    with gzip.open(EARLIER,"rt") as g:
        payload = json.load(g)
    old = json.loads((original.OLD/"inputs.json").read_text())
    (root/"pivot_tors").mkdir()
    for name,text in payload.items():
        rel = "../../pivot_tors/"+name if name.startswith("vb_") else "../prec_213/"+name
        assert sha256(text.encode()).hexdigest()==old[rel]
        if name!="ly_in.m":
            dest = root/"pivot_tors" if name.startswith("vb_") else prec
            (dest/name).write_text(text)
    assert len(list((root/"pivot_tors").glob("vb_*.txt")))==16
    from io import StringIO
    with (prec/"ly_in.m").open() as hi:
        counts = model189.compare(StringIO(payload["ly_in.m"]),hi)
    assert counts==json.loads((original.RESULTS/"reduction.json").read_text())["counts"]
    del payload
    for name in ("padic_lib.m","exact_lists.m","witt_lib.m","padic_points.m"):
        (prec/name).write_bytes((original.HERE.parent/name).read_bytes())
    for release in (original,fast):
        target = lift/Path(release.REMOTE).name
        target.mkdir()
        files = release.package()
        assert files["inputs.json"]==(release.RESULTS/"inputs.json").read_bytes()
        for name,data in files.items():
            (target/name).write_bytes(data)
        verify_inputs(target)
    print("Both pilot packages, the 852-digit model and 16 original inputs verified.")
    print("The model reduces to the archived 213-digit data.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("mode",choices=["fetch","check","restore"])
    ap.add_argument("--to",type=Path)
    args = ap.parse_args()
    if args.mode=="fetch":
        fetch()
    if args.mode=="restore":
        if not args.to:
            ap.error("restore requires --to NEW_DIRECTORY")
        restore(args.to)
    else:
        with TemporaryDirectory() as tmp:
            restore(Path(tmp)/"replay")
