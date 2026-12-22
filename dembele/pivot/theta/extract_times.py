"""Read existing Châtelet logs in pivot_lift. Print timings only, without point values."""

import csv
import json
import re
import sys
from decimal import Decimal
from hashlib import sha256
from pathlib import Path


def weil(out):
    out.writerow(
        ["digits", "run", "setup_s", "newton_s", "kernel_s", "evaluation_s", "points_s", "final_s"]
    )
    for digits, directory in [(213, "theta_d187"), (512, "theta_d191")]:
        root = Path(directory)
        batches = json.loads((root / "batches.json").read_text())["batches"]
        for batch in batches:
            run = root / "runs" / batch["run"]
            data = (run / "values.txt").read_bytes()
            assert sha256(data).hexdigest() == batch["sha256"]
            meta = batch["meta"]
            lines = (run / "log.txt").read_text().splitlines()
            assert lines[-1] == "DONE|55_Y_BATCH"
            setup, *reports = [s for s in lines if s.startswith("S55|")]
            first, last = meta["lo"], meta["hi"]
            assert setup.endswith(f"records {first}..{last}")
            assert len(reports) == batch["count"] == last - first + 1
            rows = data.decode().splitlines()
            assert len(rows) == len(reports)
            times = []
            for index, row, report in zip(range(first, last + 1), rows, reports):
                fields = row.split("|", 10)
                assert fields[:3] == ["V", str(digits), str(index)]
                a, b, move = fields[3:6]
                assert report.startswith(f"S55|{index} ({a},{b}) move {move} total {fields[9]} [")
                times.append(list(map(Decimal, fields[6:10])))
            total = reports[-1].split("[")[-1].split()[0]
            out.writerow([digits, run.name, setup.split()[1], *map(sum, zip(*times)), total])


def laurent(out):
    out.writerow(["digits", "file", "shard", "first", "last", "points_s"])
    for digits in (213, 852):
        for path in sorted(Path(f"prec_{digits}").glob("s17_*_*.out*")):
            text = path.read_text()
            lines = [s for s in text.splitlines() if s.startswith("S17|record ")]
            if not lines:
                # The first attempt at this range stopped before recording a point.
                assert digits == 213 and path.name == "s17_0_1.out"
                continue
            size, k, first, last = map(
                int,
                re.search(
                    r"(\d+) records in .*vb_(\d+)\.txt; records (\d+)\.\.(\d+)", text
                ).groups(),
            )
            # The final shard has only 15 entries even when LAST was set to 128.
            last = min(last, size)
            assert len(lines) <= last - first + 1
            if path.suffix != ".partial":
                assert "DONE|17_LIFT_POINTS" in text and len(lines) == last - first + 1
            seconds = Decimal(0)
            for i, line in enumerate(lines, first):
                assert line.startswith(f"S17|record {i} (")
                assert f"zero mod p^{digits}; reduces to the stored f_x: true" in line
                times = line.split("times [ ")[1].split(" ]")[0].split(", ")
                assert len(times) == 3
                seconds += sum(map(Decimal, times))
            out.writerow([digits, path.name, k, first, first + len(lines) - 1, seconds])


def models(out):
    out.writerow(["digits", "X_s", "Y_s", "ly_in_sha256"])
    for digits in (213, 852):
        root = Path(f"prec_{digits}")
        times = []
        for script, curve in ((15, "X"), (16, "Y")):
            written, done = (root / f"s{script}.out").read_text().splitlines()[-2:]
            assert done == f"DONE|{script}_LIFT_{curve}"
            assert written.startswith(f"S{script}|written l{curve.lower()}_in.m [")
            times.append(written.split("[")[-1].split()[0])
        out.writerow([digits, *times, sha256((root / "ly_in.m").read_bytes()).hexdigest()])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    {"weil": weil, "laurent": laurent, "models": models}[sys.argv[1]](
        csv.writer(sys.stdout, lineterminator="\n")
    )
