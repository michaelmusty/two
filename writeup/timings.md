# How long did it take to find the degree-514 polynomial?

The two main runs on Châtelet took **about 27 hours at 213 digits**
and **103 hours at 512 digits**. Together they occupied about **130
hours of elapsed time** and used **2,008.49 CPU-hours** in Magma.
The first 213-digit batch started at 17:34:55 UTC on 14 December 2026.
The original [degree-514 polynomial](../dembele/pivot/results/theta_d193/polynomial514.json)
was on disk about **5 days 19 hours** later, on 20 December.

These figures describe the successful search with normalized Weil
functions, starting with an existing curve model and torsion data.
Including the [earlier work](#what-came-before-the-two-runs) listed
below and four precision trials brings the documented subtotal to
**about 3,770 CPU-hours** on Châtelet. We have no complete timing
for the project from its inception.
The proof of the Galois group and ramification, subsequent checks
and the search for shorter equations are separate computations.

## What ran on Châtelet?

At 673, Frobenius groups the 65,535 nonzero points of the chosen
16-dimensional torsion space into 3,855 orbits of length 17.
We lifted one representative per orbit.
Each Magma worker processed a batch. Elapsed time here runs from
the first worker start to the last worker exit in each set of
batches. CPU time adds the time used by the workers running in
parallel. The [batch clocks](../dembele/pivot/results/timings/weil.csv)
include setup. When we checked the logs on 22 December, Châtelet
reported an Intel Core i9-12900K with 24 logical CPUs. The Mac
used for reconstruction had an Apple M1.

| Run | Workers | New records | Batches | Elapsed | Magma CPU-hours |
|---|---:|---:|---:|---:|---:|
| [213 digits, D187](../dembele/pivot/results/theta_d187/batches.json) | up to 20 | 3,855 | 243 | 27 h 06 min 40 s | 522.09 |
| [512 digits, D191–192](../dembele/pivot/results/theta_d191/batches.json) | 8, then 12, then 16 | 3,853 | 249 | 102 h 56 min 24 s | 1,486.40 |

**The first run let us choose a grouping.** Its four pilot
values in two batches are included above. The 241 production batches
started about ten minutes later. This accounts for the
[26 h 57 min](../dembele/certificates/trace-d187.md#result-on-15-december-2026)
previously reported from production launch through the controller's
last log entry. The 213-digit values let us
[choose a partition into 257 lines](../dembele/certificates/grouping-d188.md)
and test a quadratic basis. At that precision only 260 of 66,306
[trace matrix entries](../dembele/pivot/results/theta_d191/replay213.json)
passed our recognition test.

**The second run supplied the precision to recover the equation.**
Four single-point trials at [672 and 852 digits](../dembele/certificates/precision-d189.md)
and [512 digits](../dembele/certificates/quadratic-d190.md) used
2.38 process CPU-hours outside the table. We reused
[two trial values](../dembele/pivot/results/theta_d191/seeds.json),
one at 512 digits and one reduced from 672. The 512-digit row
includes the first 32 new points. The [controller](../dembele/pivot/results/theta_d191/launch.json)
started at 00:47:16 UTC on 16 December and reported
[full coverage](../dembele/pivot/results/theta_d192/complete.json)
at 07:43:46 UTC on 20 December, six seconds longer than the worker
interval. D192 continued the same run. The
[12-worker test](../dembele/pivot/results/theta_d192/promote192_3948078.json)
preceded the [increase to 16](../dembele/pivot/results/theta_d192/sixteen.json).

## Where did the CPU time go?

| Part of the calculation | 213 digits | 512 digits |
|---|---:|---:|
| Batch setup, CPU-hours | 5.71 | 8.03 |
| Newton lifting, CPU-hours | 112.83 | 208.69 |
| Kernels and coordinates, CPU-hours | 212.60 | 724.21 |
| Projection and determinant evaluation, CPU-hours | 190.91 | 545.44 |
| Mean CPU seconds per new point after setup | 482.19 | 1,381.27 |

The [Magma program](../dembele/pivot/theta/55_Y_batch.m) prints
per-point times and a cumulative time after writing each value.
We sum the **last cumulative reading once per batch** for the totals
in the first table. The stages above omit time between calls, including
writing records. The [single-point estimate](../dembele/pivot/results/theta_d190/cost.json)
of 999.14 seconds at 512 digits underestimated the mean under load.

The operating system also recorded process CPU time, including
startup and shutdown. All 243 D187 receipts sum to 522.10 CPU-hours.
At 512 digits the 241 receipts sum to 1,446.11 CPU-hours. The
[change of controller](../dembele/pivot/results/theta_d192/handover192.json)
left eight running batches without process receipts. Their 128
points all passed the [completion checks](../dembele/pivot/results/theta_d192/complete.json).
Their Magma clocks contributed 40.30 CPU-hours, already included
in 1,486.40. On every batch with both readings, the two differ
by less than one second.

## From the lift to the integer polynomial

The [log excerpts and file dates](../dembele/pivot/results/timings/milestones.txt)
give the following chronology for 20 December, in UTC.

| Time | Event | Evidence |
|---|---|---|
| 07:43:46 | All 3,855 values at 512 digits were ready on Châtelet. | Controller log |
| 08:48:02 | The Mac watcher recorded all 3,855 values locally. | Watcher log |
| 10:33:35 | The [degree-257 equation over the quadratic field](../dembele/pivot/results/theta_d191/polynomial257.json) was on disk. | Original file creation time |
| 12:42:43 | The monic degree-514 norm over the rationals was on disk. | Original file creation time |
| 12:42:54 | The [check at 515 integers](../dembele/pivot/results/theta_d193/norm.json) had produced its summary. | Original file creation time |

The [reconstruction program](../dembele/pivot/theta/reconstruct191.py)
reported **1,798.7 seconds** on its internal monotonic timer, just
under 30 minutes. This includes checking the archive, forming and
recognizing the matrices, computing the determinant at 8,937 split
primes, checking the coefficients and finding an irreducible
reduction. The calendar interval from the watcher's last count to
the file was longer. It includes the transfer and other time
outside the recorded timer. The separate [norm calculation](../dembele/pivot/theta/norm193.py)
has no saved runtime. The gap between the two polynomial files
does not measure the cost of the norm.

## What came before the two runs?

These are selected measurements. They give some scale to the
experiments that informed the choice of function.

| Earlier work | Recorded CPU-hours | What was timed |
|---|---:|---|
| [Five torsion points](../dembele/pivot/results/torsion_points673_log.txt) | 81.10 | Five parallel jobs in November |
| [Span checks](../dembele/pivot/results/span_check673_log.txt) | 4.01 | Four comparisons with the first point |
| [Orbit representatives](../dembele/pivot/results/enumeration673_log.txt) | 39.78 | Sixteen jobs enumerating the 3,855 representatives |
| [Models at 213 and 852 digits](../dembele/pivot/results/timings/models.csv) | 0.26 and 2.51 | Scripts 15 and 16, reused in December |
| [Laurent ratios at 213 and 852 digits](../dembele/pivot/results/timings/laurent.csv) | 309.58 and 1,318.31 | Per-point work on all 3,855 representatives at each precision |
| [Genus-16 control](../dembele/certificates/normalized-weil-d186.md) | 0.17 and 2.00 | Script 50 at 32 and 256 digits |
| [Weil values modulo 673](../dembele/certificates/weil-y-d186.md) | 1.90 | Script 52 on the 16 files |

The November ratios gave no recognizable power sums at
[213 digits](../dembele/pivot/results/power_sums_213_log.txt) or
[852 digits](../dembele/pivot/results/power_sums_852_log.txt).
The planning figure of 34 CPU-days in D170–171 came from a pilot.
The recovered 852-digit records alone used **54.93 CPU-days**.
We counted the three [per-point timers](../dembele/pivot/17_lift_points_padic.m)
once for each completed record, including 588 from 20 interrupted
batches retained by the [restart script](../dembele/pivot/full4.sh).
This excludes setup and lost work. These runs explain the search
for a function with a common denominator. The December computation
reused the model at 852 digits and evaluated a different function
at 512 digits.

## Checking the numbers

From the repository root, with Python 3.11 or later, run

```sh
python3 -B dembele/pivot/theta/timings.py
```

The [script](../dembele/pivot/theta/timings.py) reads the public
records and checks batch IDs, coverage without duplicates, process
receipts, model hashes and the hashes of the two equations. It
does not require Magma or access to Châtelet.

The three CSV files contain seconds. To regenerate one from the
original logs, use [extract_times.py](../dembele/pivot/theta/extract_times.py)
from the original `pivot_lift` directory on Châtelet, passing
`weil`, `laurent` or `models`. The extractor checks each Weil
batch's values against its manifest digest. Only the timing extracts
and selected log lines are needed for the public totals. The file
dates in the chronology were recorded on the original Mac. A new
checkout has its own filesystem dates.
