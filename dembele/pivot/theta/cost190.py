"""D190. Cost illustrations for a 512-digit campaign, with no job launches."""
from math import ceil
import json
from statistics import mean

from pilot189 import OLD
import pilot190
from trace187 import save_once
from worker187 import size


def estimate():
    cases = pilot190.verify()
    seeds = {(r["k"],r["i"]) for r in cases.values() if r["precision"]>=512}
    assert seeds=={(0,1),(15,15)}
    remaining = [size(k)-sum(j==k for j,i in seeds) for k in range(16)]
    # Each seed is at a boundary, so each file now has one contiguous interval.
    count = sum(remaining)
    batches = sum(ceil(n/16) for n in remaining)
    assert (count,batches)==(3853,241)
    row = cases["a512"]
    point = row["times"][-1]
    peak = row["rss_kib"]/2**20
    setup = row["setup"]
    hours = (point*count+setup*batches)/3600
    history = json.loads((OLD/"batches.json").read_text())["times"]
    old_pilots = [row[-1] for row in history if (row[0],row[1]) in {(0,1),(0,2),(15,14),(15,15)}]
    assert len(old_pilots)==4 and len(history)==3855
    stress = mean(x[-1] for x in history)/mean(old_pilots)
    return dict(precision=512,existing_labels=[[1,0],[0,244]],remaining=count,
                batches_of_at_most_16=batches,single_record_seconds=point,setup_seconds=setup,
                cpu_hours=round(hours,2),d187_slowdown=round(stress,4),
                cases=[dict(workers=w,peak_sum_gib=round(peak*w,2),
                            days_at_pilot_rate=round(hours/(24*w),2),
                            days_with_d187_slowdown=round(hours*stress/(24*w),2))
                       for w in (8,10,12)])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    report = estimate()
    print(json.dumps(report,indent=2))
    save_once(pilot190.RESULTS/"cost.json",report)
