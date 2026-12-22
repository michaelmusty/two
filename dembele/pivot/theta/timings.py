"""Check and total the saved discovery timings using only the Python standard library."""

import csv
import json
import re
from datetime import UTC, datetime
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
TIMES = RESULTS / "timings"
KEYS = {(k, i) for k in range(16) for i in range(1, 16 if k == 15 else 257)}


def read(name):
    return json.loads((RESULTS / name).read_bytes(), parse_float=Decimal)


def records(name, digits):
    with (TIMES / name).open() as f:
        return [r for r in csv.DictReader(f) if int(r["digits"]) == digits]


def hours(name, seconds):
    print(f"  {name}: {seconds:.3f} s = {seconds / 3600:.4f} CPU h")


def earlier():
    print("Earlier Magma timers")
    total = Decimal(0)

    def record(name, seconds):
        nonlocal total
        total += seconds
        hours(name, seconds)

    for name, pattern, count in [
        ("torsion_points673_log", r"DONE\|08_TORSION_POINT\|additions \d+\|cpu ([\d.]+)", 5),
        ("span_check673_log", r"independent over F_256: true \[([\d.]+) s\]", 4),
        ("enumeration673_log", r"DONE\|12_ENUMERATE.*? \[([\d.]+) s\]", 16),
    ]:
        matches = re.findall(pattern, (RESULTS / f"{name}.txt").read_text())
        assert len(matches) == count
        record(name, sum(map(Decimal, matches)))
    for digits, stage in [(213, 187), (852, 191)]:
        (row,) = records("models.csv", digits)
        assert (
            read(f"theta_d{stage}/inputs.json")[f"../prec_{digits}/ly_in.m"] == row["ly_in_sha256"]
        )
        record(f"Models at {digits}", Decimal(row["X_s"]) + Decimal(row["Y_s"]))
        seen = []
        partial = 0
        rows = records("laurent.csv", digits)
        for r in rows:
            span = range(int(r["first"]), int(r["last"]) + 1)
            assert span and Decimal(r["points_s"]) > 0
            seen.extend((int(r["shard"]), i) for i in span)
            if r["file"].endswith(".partial"):
                partial += len(span)
        assert len(seen) == len(KEYS) and set(seen) == KEYS
        record(f"Laurent {digits} ({partial} recovered)", sum(Decimal(r["points_s"]) for r in rows))
    for pattern, count in [("weil_32_*.txt", 1), ("weil_256_*.txt", 11), ("weil_y673_??.txt", 16)]:
        logs = [p.read_text() for p in RESULTS.glob(pattern)]
        assert len(logs) == count
        times = [re.findall(r"^S(?:50|52)\|.*? \[([\d.]+) s\]$", s, re.MULTILINE)[-1] for s in logs]
        record(pattern, sum(map(Decimal, times)))
    return total


def lifts(digits, stage):
    print(f"D{stage}, {digits} digits")
    data = read(f"theta_d{stage}/batches.json")
    rows = records("weil.csv", digits)
    batches = {r["run"]: r for r in data["batches"]}
    assert len(batches) == len(rows) == len(data["batches"])
    assert {r["run"] for r in rows} == batches.keys()
    seen, exits, ends, missing = [], [], [], {}
    for row in rows:
        batch = batches[row["run"]]
        m = batch["meta"]
        assert m["source"] == data["source"] and batch["count"] == m["hi"] - m["lo"] + 1
        seen.extend((m["k"], i) for i in range(m["lo"], m["hi"] + 1))
        final = Decimal(row["final_s"])
        points = Decimal(row["points_s"])
        assert 0 <= final - points - Decimal(row["setup_s"]) < 1
        parts = sum(Decimal(row[k]) for k in ("newton_s", "kernel_s", "evaluation_s"))
        assert abs(parts - points) < Decimal("0.1")
        receipt = batch.get("exit") if stage == 187 else batch.get("verified")
        if receipt:
            assert receipt["done"] and receipt.get("code", receipt.get("exit")) == 0
            assert 0 <= receipt["cpu"] - final < 1
            exits.append(receipt["cpu"])
            ends.append(m["start"] + receipt["wall"])
        else:
            missing[batch["run"]] = batch["sha256"]
    assert len(seen) == len(set(seen)) and set(seen) <= KEYS
    if stage == 187:
        assert not missing and set(seen) == KEYS
        assert sum(t[-1] for t in data["times"]) == sum(Decimal(r["points_s"]) for r in rows)
    else:
        done = read("theta_d192/complete.json")
        assert done["complete"] and done["records"] == len(KEYS)
        assert missing == {b["run"]: b["sha256"] for b in done["observed"] if b["done"]}
        seeds = read("theta_d191/seeds.json")
        assert KEYS - set(seen) == {(r["k"], r["i"]) for r in seeds} == {(0, 1), (15, 15)}
        assert max(ends) < datetime.fromisoformat(done["utc"]).timestamp()
        assert all(
            datetime.fromisoformat(b["utc"]).timestamp() < max(ends) for b in done["observed"]
        )
    print(f"  {len(seen)} points in {len(rows)} batches")
    start = min(r["meta"]["start"] for r in batches.values())
    print(f"  First worker to last recorded exit: {max(ends) - start:.2f} elapsed s")
    hours(f"Process receipts ({len(exits)} batches)", sum(exits))
    hours(
        "Magma clocks without exit receipts",
        sum(Decimal(r["final_s"]) for r in rows if r["run"] in missing),
    )
    for k in ("setup_s", "newton_s", "kernel_s", "evaluation_s", "points_s", "final_s"):
        seconds = sum(Decimal(r[k]) for r in rows)
        hours(k, seconds)
        if k == "points_s":
            print(f"  Mean per point after setup: {seconds / len(seen):.2f} CPU s")
    return sum(Decimal(r["final_s"]) for r in rows), start, max(ends) - start


def milestones(first):
    log = (TIMES / "milestones.txt").read_text()
    launch = read("theta_d191/launch.json")["controller_line"]
    finish = read("theta_d192/complete.json")["utc"]
    assert (
        launch in log
        and f"{finish} FULL COVERAGE " + read("theta_d191/batches.json")["sha256"] in log
    )
    launched = datetime.fromisoformat(launch.split()[0])
    print("512-digit controller interval", datetime.fromisoformat(finish) - launched)
    print("Reconstruction timer", re.search(r"Finished in ([\d.]+) seconds", log)[1], "s")
    files = re.findall(r"^(\S+Z) ([a-f0-9]{64}) (theta_d\S+)$", log, re.MULTILINE)
    assert len(files) == 3
    for stamp, digest, name in files:
        assert sha256((RESULTS / name).read_bytes()).hexdigest() == digest
        if name.endswith("polynomial514.json"):
            print(
                "First pilot to recorded norm file",
                datetime.fromisoformat(stamp) - datetime.fromtimestamp(float(first), UTC),
            )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    earlier_time = earlier()
    first_time, first_start, first_span = lifts(213, 187)
    second_time, _, second_span = lifts(512, 191)
    print(f"Combined worker intervals: {(first_span + second_span) / 3600:.4f} elapsed h")
    hours("Both sets of Magma batch clocks", first_time + second_time)
    pilots = ["theta_d189/a672", "theta_d189/b672", "theta_d189/a852", "theta_d190/a512"]
    pilot_time = sum(read(f"{p}.json")["exit"]["cpu"] for p in pilots)
    hours("Four precision trials separately", pilot_time)
    hours("Selected Châtelet computations", earlier_time + pilot_time + first_time + second_time)
    milestones(first_start)
