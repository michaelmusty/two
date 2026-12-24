"""Sample the active GP process around short-lived memory peaks, read-only."""

import json
import time
from datetime import datetime, timezone
from pathlib import Path


def main():
    active = json.loads(Path("active.json").read_text())
    status = Path("/proc") / str(active["pid"]) / "status"
    work = Path(active["work"])
    if (status.parent / "cwd").resolve() != work.resolve():
        raise SystemExit("Active directory mismatch")
    last, prev = -1, None
    deadline = time.monotonic() + active["limit_s"] + 30
    with (work / "run.log").open() as log, status.open() as stream:
        log.seek(0, 2)
        while time.monotonic() < deadline:
            now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            try:
                stream.seek(0)
                mem = {
                    line.split(":")[0]: int(line.split()[1])
                    for line in stream
                    if line.startswith(("VmRSS:", "VmHWM:", "VmSwap:"))
                }
            except ProcessLookupError:
                break
            if "VmRSS" not in mem:
                break
            events = [s.strip()[:150] for s in log.readlines() if not s.startswith("I/O:")]
            current = mem["VmRSS"]
            if events or last < 0 or abs(current - last) >= 65536:
                print(json.dumps({"utc": now, **mem, "events": events}), flush=True)
                last = current
            prev = now, mem
            time.sleep(0.05 if current > 27 * 1024**2 else 1)
        if prev:
            print(json.dumps({"utc": prev[0], **prev[1], "events": ["last sample"]}), flush=True)


if __name__ == "__main__":
    main()
