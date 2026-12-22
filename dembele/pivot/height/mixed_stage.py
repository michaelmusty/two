"""Stage a separate CC run beside D187. Never modify the old model or results."""

import json
import sys
from hashlib import sha256
from pathlib import Path

from mixed_coordinates import PIVOT, N, inputs, label, size
from mixed_lift import replace_once
from mixed_pilot import sources, verified


def package():
    first = verified()
    _, table = inputs()
    residues = []
    for k in range(16):
        shard = []
        for i in range(1, size(k) + 1):
            a, b = label(k, i)
            shard.append([a, b, *table[a, b][1]])
        residues.append(shard)
    info = json.loads((PIVOT / "results/theta_d187/inputs.json").read_text())
    worker = (PIVOT / "theta/worker187.py").read_text()
    assert sha256(worker.encode()).hexdigest() == info["worker187.py"]
    worker = replace_once(worker, "N = 213", f"N = {N}")
    code = (PIVOT / "theta/campaign187.py").read_text()
    # Use the original restart, validation and assembly routines. The D187
    # recognition step is specific to AA and is replaced by mixed_coordinates.
    code = code[: code.index("def analyse(")] + code[code.index("def main():") :]
    code = replace_once(code, "choices=range(1,25),default=20", "choices=range(1,17),default=16")
    code = replace_once(code, 'print("D187 controller PID"', 'print("CC controller PID"')
    code = replace_once(code, "    analyse(expected)", '    print("DONE|CC",flush=True)')
    files = {
        "worker187.py": worker,
        "batch.m": sources()["single"] + "\n",
        "campaign.py": code,
        "expected.json": json.dumps({"first": first, "residues": residues}, separators=(",", ":"))
        + "\n",
    }
    manifest = {name: h for name, h in info.items() if name.startswith("../")}
    assert len(manifest) == 22
    manifest.update({name: sha256(text.encode()).hexdigest() for name, text in files.items()})
    files["inputs.json"] = json.dumps(manifest, sort_keys=True, indent=2) + "\n"
    return files


def stage(dest):
    files = package()
    parent = dest.resolve().parent
    assert dest.name == "theta_ac112" and (parent / "prec_213").is_dir()
    for name, digest in json.loads(files["inputs.json"]).items():
        if name.startswith("../"):
            assert sha256((parent / name[3:]).read_bytes()).hexdigest() == digest, name
    dest.mkdir(exist_ok=True)
    for name, text in files.items():
        path = dest / name
        if not path.exists():
            with path.open("x") as f:
                f.write(text)
        assert path.read_text() == text, name
    print(
        "Checked 22 input digests and the CC release",
        sha256(files["inputs.json"].encode()).hexdigest(),
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    stage(Path(sys.argv[1]))
