"""Measure the current offline D191 restore, estimate space and check recovery."""
import argparse
import gzip
from hashlib import sha256
import json
from math import ceil
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from unittest.mock import patch

import backup191 as backup
from campaign191 import P, N, SEEDS, FIRST, plan_first, utc, GIB, check_files
from chatelet191 import DEST, host
from trace187 import save_once


def storage():
    before = shutil.disk_usage(DEST).free
    snapshot = backup.RECEIPT.read_bytes()
    info = json.loads(snapshot)
    # The temporary restore must be possible with no Chatelet calls.
    offline = AssertionError("network access during recovery")
    with TemporaryDirectory(dir=backup.BACKUP) as td, patch.object(host,"remote",side_effect=offline), \
            patch.object(host,"rexec",side_effect=offline):
        root = Path(td)/"recovery"
        done = backup.restore(root)
        target = root/"pivot_lift/theta_d191"
        assert check_files(target)==info["source"]
        if snapshot!=backup.RECEIPT.read_bytes():
            raise RuntimeError("Mirror advanced during this check. Rerun on the new snapshot.")
        disk = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
        raw = sum((p/"values.txt").stat().st_size for p in (target/"runs").glob("*"))
        assert raw==sum(r[1] for r in info["runs"].values())
        assert len(done)==info["records"]
        missing = plan_first(done)
        assert sum(hi-lo+1 for _,lo,hi in missing)==len(FIRST-done.keys())
    # Sample at most 128 distinct records, in the final serialization.
    sample = sorted(done.items())[:128]
    encoded = b"".join((json.dumps([k,i,*r["label"],r["z"]],separators=(",",":"))+"\n").encode()
                       for (k,i),r in sample)
    estimate = ceil(len(gzip.compress(encoded,compresslevel=3,mtime=0))*3855/len(sample))
    n = len(done)-len(SEEDS)
    raw_est = ceil(raw*3853/n) if n else None
    # Allowances are for one run, with no accumulating full snapshots.
    # 100 MiB per uncompressed or compressed values file is conservative
    # for a 24.7 kB record. Extra format and temporary-file space included.
    matrix = 66306*(((P**N-1).bit_length()+7)//8)
    mib = dict(mirror_and_metadata=110,archive=100,both_matrix_precisions=60,
               crt_and_matrix_text=180,polynomial_and_receipts=300,
               additional_full_restore=450,other_scratch=300)
    budget = sum(mib.values())*2**20
    free = min(before,shutil.disk_usage(DEST).free)
    assert free>budget+4*GIB
    timings = [r["times"][-1] for key,r in done.items() if key not in SEEDS]
    return dict(checked_utc=utc(),mirror_utc=info["utc"],source=info["source"],
                mirror_sha256=sha256(snapshot).hexdigest(),free_bytes=free,
                records=len(done),pilots=len(SEEDS),warmup_covered=len(FIRST&done.keys()),
                new_value_bytes=raw,offline_tree_bytes=disk,remaining_first_ranges=missing,
                mean_lift_cpu_s=round(sum(timings)/n,2) if n else None,
                projected_raw_bytes=raw_est,projected_gzip_bytes=estimate,
                gzip_sample_records=len(sample),matrix_pair_bytes=matrix,
                planning_allowances_mib=mib,planned_bytes=budget,
                minimum_free_bytes_for_analysis=4*GIB,mirror_interval_s=backup.POLL)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--save",type=Path,help="new dated report")
    args = ap.parse_args()
    result = storage()
    print(json.dumps(result,indent=2))
    if args.save:
        save_once(args.save,result)
