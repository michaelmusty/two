"""Add the working paper and short checks to a copy of the proof archive."""
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "dembele/pivot/results/theta_d196/cache/field-proof.zip"
EXPECTED = "b1e5cb884831f76b9974972b186563486c006861ea3a4ed1a0137109155b29ba"
OUTPUT = HERE / "cache/paper-proof.zip"
PAPER = ("draft.pdf", "check31.py", "check_cube.py")
GUIDE = """# Reading and verifying the working draft

Open [the article](writeup/explicit-field/draft.pdf). Section 7 maps the
proofs to the files. This copy adds the PDF and two short checks to the
original field archive. The earlier notes in README.md and dembele/
use a different witness for the same cubic identity. The proof in
the article uses the residue at 31.

From this directory use a clean extraction and run

```sh
shasum -a 256 -c PAPER-SHA256SUMS
shasum -a 256 -c SHA256SUMS
sage -python -B writeup/explicit-field/check31.py
python3 -B writeup/explicit-field/check_cube.py
sh verify.sh
```

On systems providing sha256sum use `sha256sum -c` for the manifests.
See [the original guide](README.md) for system requirements. For an
installation test use `sh verify.sh quick` in place of the final
command. That run skips the large determinants and 813 of 815 batches.
Keep assertions enabled. Section 6 describes discovery, which is
outside this verification archive.
"""


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    stale = [name for name in ("opening.md", "group.md", "local.md", "discovery.md",
                               "verification.md", "build.py")
             if (HERE / name).stat().st_mtime > (HERE / "draft.pdf").stat().st_mtime]
    if stale:
        raise SystemExit("Rebuild draft.pdf before packaging changes to " + ", ".join(stale))
    OUTPUT.parent.mkdir(exist_ok=True)
    tmp = OUTPUT.with_suffix(".part")
    copyfile(REFERENCE, tmp)
    if digest(tmp) != EXPECTED:
        raise SystemExit("Reference archive differs from the reviewed input.")
    prefix = "field-proof/"
    additions = {"writeup/explicit-field/" + name: (HERE / name).read_bytes() for name in PAPER}
    additions["PAPER.md"] = GUIDE.encode()
    with ZipFile(tmp, "a") as z:
        inputs = {**additions, "SHA256SUMS": z.read(prefix + "SHA256SUMS")}
        additions["PAPER-SHA256SUMS"] = "".join(
            f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(inputs.items())
        ).encode()
        for name, data in sorted(additions.items()):
            if prefix + name in z.namelist():
                raise ValueError("Duplicate entry " + name)
            entry = ZipInfo(prefix + name, (2026, 12, 20, 0, 0, 0))
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(tmp) as z:
        for filename in ("PAPER-SHA256SUMS", "SHA256SUMS"):
            for row in z.read(prefix + filename).decode().splitlines():
                expected, name = row.split("  ", 1)
                if sha256(z.read(prefix + name)).hexdigest() != expected:
                    raise ValueError("Mismatch in " + name)
    tmp.replace(OUTPUT)
    stamp = f"{digest(OUTPUT)}  {OUTPUT.name}\n"
    OUTPUT.with_suffix(".sha256").write_text(stamp)
    print(stamp, end="")


if __name__ == "__main__":
    main()
