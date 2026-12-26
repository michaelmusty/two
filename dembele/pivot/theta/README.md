# Normalized Weil values, the explicit field and its verification (D186–216 and D219)

The [proposal](../../certificates/theta-proposal-d186.md), [degree-17 result](../../certificates/normalized-weil-d186.md) and [genus-64 calculations](../../certificates/weil-y-d186.md) explain the mathematics. Run the following from the repository root with assertions enabled.

## D219

The [rigidity calculation](../../certificates/rigidity-d219.md)
uses the D213 differentials and the D215 target. Run from the
repository root with SageMath, NumPy and assertions enabled.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sage -python -B rigidity219.py
sage -python -B -m unittest -v test_219
```

All three ranks are 189. The records at [31](../results/theta_d219/rank31.json)
and [97](../results/theta_d219/rank97.json) include the indices
of the minors and their determinants. The tests check those rows
at a different point and verify the scalar controls.

## D213 through D216

For the [Cartier calculation](../../certificates/cartier-d213.md),
[geometric endomorphism argument](../../certificates/endomorphisms-d214.md),
[lifting criterion](../../certificates/lift-d215.md) and
[one-point test](../../certificates/point-d216.md) run locally
with SageMath 10.6, NumPy and assertions enabled.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
sage -python -B cartier213.py
sage -python -B endo214.py
sage -python -B lift215.py
sage -python -B point216.py
sage -python -B -m unittest -v test_213 test_214 test_215 test_216
```

The scripts compare existing records byte for byte. The tests
recompute the [31](../results/theta_d213/cartier31.json) and
[97](../results/theta_d213/cartier97.json) matrices on different
branches, check the [powers and determinants](../results/theta_d214/field.json)
in one splitting field and verify the [sextic predictions](../results/theta_d215/target.json).
The [ramification point record](../results/theta_d216/point.json)
includes the evaluation column, differential row, first 31 local
coefficients and values of the functional on successive powers
of Cartier. Input and output conventions are in D213 and D216.
The local archive at `../results/theta_d216/cache/identification-d213-d216.zip`
has all inputs for these 15 tests. It omits earlier proofs and
the full project test suite. No Magma or remote access is needed.

## D211 and D212

Read the [sextic computation](../../certificates/sextic-d211.md)
and [Tate pairing calculation](../../certificates/tate-d212.md).
For the local replay with SageMath and the saved Magma logs, run

```sh
cd dembele/pivot/theta
sage -python -B sextic211.py
sage -python -B tate212.py
sage -python -B -m unittest -v test_211 test_212
```

Add `--discover` to the first command that uses Sage to repeat
the PARI subfield search. The [octics](../results/theta_d211/octics.json)
and the [trace data](../results/theta_d211/traces.json) give an
exact divisibility check. The [pairing data](../results/theta_d212/pairing.json)
use the [Weil and Tate signs](../results/theta_d212/tate.log) and
the [norm log](../results/theta_d212/norm.log). The tests try
every slope, every coefficient embedding and every residue in
the check modulo eight.

For the optional read-only Magma runs on the existing Chatelet
project use `python3 -B run212.py` and `python3 -B run212.py --norm`
from this directory. Both commands check the D187 input hashes
and compare the result rows if logs already exist. Alternatively
the local `../results/theta_d212/cache/identification-d211-d212.zip`
contains the exact input files and two standalone Magma scripts.
From the extracted root on a licensed machine use

```sh
cd local/pivot_lift/prec_213
magma -b tate.m
magma -b norm.m
```

The Sage replay checks the recorded measurements and all subsequent
linear algebra. Only the Magma runs repeat the measurements.

## D207 through D210

Read the [branch field](../../certificates/branch-field-d207.md),
[mod-3 classes](../../certificates/branch-module-d208.md),
[conditional modularity proof](../../certificates/prym-d209.md)
and [geometric criterion](../../certificates/geometric-d210.md).
Use SageMath 10.6 with PARI and NumPy. From the repository root run

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
sage -python -B branch207.py
sage -python -B prym209.py
sage -python -B geometric210.py
sage -python -B -m unittest -v test_207 test_208 test_209 test_210
```

The first script verifies the [two root identities](../results/theta_d207/witness.json)
and [nonic certificate](../results/theta_d207/field.json). To repeat
the PARI search add `--discover`. The D208 tests use generic matrices
for the chosen polynomial presentation of $\mathbf F_9$ and verify
the dependence test again using all two-row minors. The default
dense implementation in this Sage version gave inconsistent ranks
for that presentation.

The [31 calculation](../results/theta_d209/counts.json) enumerates
the base curve by a pencil and computes the normalized fibres.
Over the quadratic field it only needs a lower bound. The tests
also count roots by trying all 961 values in integer coordinates.
The [97 calculation](../results/theta_d210/descent.json) repeats
the enumeration from scratch. Its separate test of powers modulo
29 uses a predicted Hecke polynomial. The checks prove no equality
between that polynomial and the explicit curve's full Euler factor.
The 14 tests require no remote machine.

## D204 through D206

Read the [trace field argument](../../certificates/trace-field-d204.md),
[criterion at 3](../../certificates/switch-d205.md) and
[Eisenstein congruence](../../certificates/eisenstein-d206.md). From the
repository root, run the following with SageMath and its PARI library.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
sage -python -B tracefield204.py
sage -python -B switch205.py
sage -python -B eisenstein206.py
sage -python -B -m unittest -v test_204 test_205 test_206
```

The first script compares the [D204 certificate](../results/theta_d204/small.json)
of unit products and quadratic and cubic fields. The second compares
the [D205 certificate](../results/theta_d205/three.json) of the
relative class number and Newton polygons. It reads the
[level survey](../../data/computed/levelraise_p2k_charpolys.m)
and [Hecke data at 673](../results/hecke673_polys.m). The third
checks the [D206 certificate](../results/theta_d206/congruence.json)
of the level-32 calculation through 128 coefficients. The tests include
real root isolation, certified class groups, local maximal orders and
the PARI calculation of the cusp form.
These computations check arithmetic inputs. The existence and
modularity arguments and the comparison with the explicit field
are separate mathematical questions.

## D200 through D203

Read the [dyadic proof draft](../../certificates/dyadic-equality-d200.md),
[global modularity criteria](../../certificates/modularity-d201.md),
[oriented traces](../../certificates/oriented-traces-d202.md)
and [descent at 89](../../certificates/descent-d203.md).
These checks run locally in the main repository, outside the D196
offline archive. They require Sage, the saved Hecke inputs under
`dembele/data/computed` and the D194 and D196 results. For D202,
`../results/theta_d196/cache/input.bin` is the D196 worker input.
If absent, use the D196 input preparation below.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
sage -python -B dyadic200.py
sage -python -B companion201.py
sage -python -B orient202.py
sage -python -B irreducible203.py
sage -python -B -m unittest -v test_200 test_201 test_202 test_203
```

The scripts compare the generated JSON with [D200](../results/theta_d200/local.json),
[D201](../results/theta_d201/prime89.json), [D202](../results/theta_d202/oriented.json)
and [D203](../results/theta_d203/check89.json).
The original 512-digit quartic sums may also be recomputed with
`sage -python -B cross194.py` given the D191 inputs. The test suite
checks arithmetic and includes a deliberately inconsistent coefficient
embedding. The lifting arguments require mathematical review.

## D195 through D198

Read the [field proof](../../certificates/field-d193.md), the
[cubic identity](../../certificates/group-d196.md), the
[discriminant calculation](../../certificates/local-d197.md), the
[trace computation](../../certificates/labels-d198.md) and the
[comparison with Dembélé](../../certificates/identification-d199.md).
The [D195 search](../../certificates/character-d195.md) explains the
origin of the proof matrices. All [815 packets](../results/theta_d196/verified.json)
passed, covering 52,160 primes and four embeddings at each prime.
The [run log](../results/theta_d196/run.log) covers the two-packet
trial and the remaining 813 packets. The finite trace comparisons
alone cannot identify the field.

### Reproduction from the standalone bundle

Compare `field-proof.zip` with the [SHA-256 checksum](../results/theta_d196/field-proof.sha256)
from 20 December 2026. The reference archive is 88,028,849 bytes.
Extract the archive. From the extracted `field-proof` directory,
run `sh verify.sh quick` for the local, trace and witness checks and the
first two proof packets. Run `sh verify.sh` for a full offline replay
including the D193 determinants and every D196 packet. The full
calculation can take hours. Set `WORKERS` to an integer between 1 and
16 for the group calculation. The default is 2. Use a 64-bit
little-endian installation with the dependencies in the D193 section.
After interruption the same command reuses completed packets. No
geometric archives are needed for this replay. A fresh extraction
passed the quick replay. All 66 checksums and all 17 tests passed
again in the final archive with the complete verification record.

### Reproduction from the repository

The first three scripts use the D187 and D191 archives and the original
D191 matrix cache. To rebuild a missing `matrices_512.bin`, run
`sage -python -B reconstruct191.py` in this directory with the archives
and D191 inputs available. The D195 basis computation uses about 1 GiB
of memory. The single extra Newton lift uses the known exact polynomial
and matrix pair. It does not recompute the geometric points.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sage -python -B cubic195.py
sage -python -B basis195.py
sage -python -B pairs195.py
sage -python -B check195.py
sage -python -B prepare196.py
python3 -B chatelet196.py local
sage -python -B audit196.py
sage -python -B direct196.py
sage -python -B check195.py --proof-input
sage -python -B signature197.py
sage -python -B labels198.py
sage -python -B traces198.py
python3 -B compare199.py
python3 -B package196.py
```

The packaging command creates the standalone archive in
`../results/theta_d196/cache/field-proof.zip`. The controller's
`local` command prepares the manifest and copies inputs into that cache.
It makes no network call. To repeat just the bounded computation here,
run the commands below. Remove `--stop 2` for the full 52,160 primes.

```sh
prefix=$(sage -python -B -c 'from sage.env import SAGE_LOCAL; print(SAGE_LOCAL)')
python3 -B run196.py --base ../results/theta_d196/cache --prefix "$prefix" --workers 2 --stop 2
```

For the full test suite, with the earlier data present, run

```sh
sage -python -B -m unittest -v test_theta test_y test_187 test_188 test_189 test_190 test_191 test_192 test_193 test_194 test_195 test_196 test_197 test_198 test_199 test_200 test_201 test_202 test_203 test_204 test_205 test_206 test_207 test_208 test_209 test_210 test_211 test_212 test_213 test_214 test_215 test_216
```

### Chatelet verification and recovery

The dedicated directory is `two_remote_magma/pivot_lift/theta_d196`.
The local release and input must agree with the saved SHA-256 hashes.
The `data` and `stage` commands of `chatelet196.py` upload the binary
and the small files, respectively. The `trial` command runs two workers
on the first two packets. The `launch` command runs up to 16 workers on
remaining packets. The controller holds an exclusive lock. Each worker
starts with positive and negative controls and uses about 100 MiB.

Use `python3 -B chatelet196.py status` to display the current process,
memory and latest log lines and fetch completed receipts. The
`watch` command does the fetch once a minute until complete. It can
run detached in a local screen session. The local and remote receipts
are checked against the same prime ranges and release. Losing the Mac
does not terminate a detached remote run. If Chatelet restarts with
the project volume intact, `launch` skips completed packets. If the
volume is lost, the locally mirrored receipts and exact inputs suffice
to continue. Copy the checked receipts from `cache/remote` to
`cache/receipts` without overwriting conflicting files, then use the
local controller. A fresh extraction of the bundle starts from scratch.

## D193 and D194

The [D193 proof](../../certificates/field-d193.md) starts with the
[exact degree-257 polynomial](../results/theta_d191/polynomial257.json).
It proves that the [degree-514 norm](../results/theta_d193/polynomial514.json)
has nonsolvable splitting field ramified at just 2 among finite primes.
The [D194 comparison](../../certificates/cross-ratios-d194.md) gives
evidence for the group and the connection to Dembélé's field. The
later group calculation above uses a different criterion.

Use a 64-bit SageMath installation with FLINT, GMP, their development
headers, a C compiler, gmpy2 and NumPy. The run here used SageMath
10.6 on the Mac. All steps are offline. From the repository root run

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sage -python -B norm193.py
sage -python -B frobenius193.py
sage -python -B discriminant193.py
sage -python -B verify193.py
sage -python -B dyadic193.py
sage -python -B eisenstein193.py
```

The discriminant calculation stores restartable residue packets and
the four full integer coordinates in the ignored directory
`../results/theta_d193/cache/`. It checks for 1 GiB of free space
before starting. The first run took about two minutes here. The
second check reads those coordinates but recomputes the polynomial
from the original triples, verifies both determinants using a separate
set of primes and repeats the square and gcd tests. It took about
three minutes. The two dyadic scripts verify the local discriminant
by different methods. No lift archive or Magma process is needed for
the D193 field calculation.

To create the standalone D193 verification bundle from this directory,
run `python3 -B package193.py`. Extract the resulting
`../results/theta_d193/cache/field193.zip` and run `sh verify.sh`
inside the extracted `field193` directory. A fresh extraction passed
all six computations and seven field tests offline. The bundle includes
the proof, both polynomials, the comparison data and SHA-256 checksums.

To load the degree-514 polynomial in a Sage Python session in this
directory, use

```python
import json
from pathlib import Path
from sage.all import ZZ, PolynomialRing

path = Path("../results/theta_d193/polynomial514.json")
coeff = [ZZ(int(x, 16)) for x in json.loads(path.read_bytes())["coefficients"]]
H = PolynomialRing(ZZ, "X")(coeff)
assert H.is_monic() and H.degree() == 514
```

The next commands reproduce the D194 diagnostics and run the tests.
The cross-ratio and subline calculations use the D187 and D191 lift
archives. The matching script checks against the saved D159 survey
and constituent files.

```sh
sage -python -B cross194.py
sage -python -B sublines194.py
sage -python -B match194.py
sage -python -B -m unittest -v test_193 test_194
```

Run `sage -python -B -m unittest -v test_theta test_y test_187 test_188 test_189 test_190 test_191 test_192 test_193 test_194`
for the full suite with the earlier data present. All 58 tests passed.
Recomputed deliverables are compared with the saved files before any
write. The earlier launch and recovery procedures below are historical.

## D192

The [run finished](../results/theta_d192/complete.json) on 20 December
2026. The watcher mirrored all 3,855 records and completed the
[exact reconstruction](../../certificates/production-d191.md).
From `dembele/pivot/theta`, run `sage -python -B verify191.py` to
check the [polynomial](../results/theta_d191/polynomial257.json)
offline. See the [independent factorization](../../certificates/production-d191.md#nonsolvability-of-the-saved-polynomial)
for a check that needs only the polynomial file and SageMath.

The following commands describe the original run. D192 shared the
D191 computation and the Mac watcher. The D191 arithmetic and input
manifest were unchanged.

The [12-worker trial](../results/theta_d192/twelve.json) began
16 December 2026 at 16:11:10 UTC. The [promotion record](../results/theta_d192/promote192_3948078.json)
counts 68 new points in 7,230 seconds. The [first 16-worker sample](../results/theta_d192/sixteen.json)
is at 18:12:21 UTC. The monitoring window in subsequent status output
continues to describe the 12-worker trial. For the new rate use the
change in checked records and elapsed wall time since this sample.

```sh
python3 -B chatelet192.py status
tail -n 5 ../results/theta_d191/backup/watch.log
python3 -B -m unittest -v test_192
```

The status command rechecks all 213-digit reductions, checks that the
open batches have disjoint unwritten ranges, and reports the controller
and workers. It fetches the handover, promotion and inherited completion
receipts under `../results/theta_d192/`. The live files on Chatelet
are `campaign192.log` and `state192.json` under `theta_d191`.

The one-time handover checked the original controller's command, process
start time, directory, open lock and children. It stopped only that
controller. The new controller reserved all pending indices assigned to
the eight inherited workers, including points currently being evaluated.
Their Magma processes continued. Each retained the D191 lock descriptor.
The D192 scheduler holds a separate controller lock and acquires the
D191 lock as soon as the inherited descriptors close.

For these eight workers D192 checks the Magma completion marker, the
entire expected interval and the value file digest. It records a separate
`observed192.json` with no exit status because the new scheduler is
not the original parent. The D191 archive reads their checked lines
using the same logic as an interrupted run. D192 checks exit codes and
peak RSS for all workers it starts. The original D191 status display
does not distinguish the inherited completion receipts.

### Concurrency and recovery

First reach 12 workers. Every 32 seconds or so, sample a rolling window
of at least two hours. The controller can start the next four workers
when the following conditions hold together.

- At least 26 checked points per hour and 12 active workers in at least
  90% of samples, including 12 active at the transition.
- At least 12 GiB projected free at every sample after allowing for
  16 workers. Budget 4.25 GiB per worker, increased if a subsequent
  measured peak plus 0.25 GiB is larger.
- No kernel out-of-memory kills, at most 64 MiB swapped out in the
  window and one-minute load averages at most 20.

Immediately before increasing the target, the scheduler verifies the
original inputs again and checks the full inventory for duplicates.
It staggers starts by at least 12 seconds. It withholds new starts if
the current load reaches 22 or projected memory falls below the reserve.
The live monitor lists any remaining conditions in `holds`.

After a controller failure, check the live process and worker list
before restarting. Let any surviving Magma processes finish. If D192
has to be staged again on the restored D191 tree, use
`python3 -B chatelet192.py stage`. The command verifies the original
release and refuses to replace a different file. To resume with a
fresh log, run `python3 -B chatelet192.py resume --log resume192-1.log`
and pass the same log name to `status`. This rebuilds the queue
from all checked records and starts a new observation window at 12.
The original `takeover` command only applied to the live eight-worker
D191 controller. Backup, reconstruction and the offline checks below
continue to use the D191 results directory.

## D191

See [the 512-digit calculation](../../certificates/production-d191.md).
Run the following commands from `dembele/pivot/theta` with assertions
enabled. Results live in `../results/theta_d191/`. The remote relative
directory is `two_remote_magma/pivot_lift/theta_d191`. The
[launch record](../results/theta_d191/launch.json) identifies the
original controller. After the D192 handover, use

```sh
python3 -B chatelet192.py status
screen -ls
tail -n 12 ../results/theta_d191/backup/watch.log
```

The remote status count includes both initial points and all valid
lines in open and closed runs. It verifies the release, checks the
reductions at 213 digits and reports each active worker and its RSS.
After 32 new points, `warmup.json` records timing, memory and individual
batch results. The controller proceeds automatically. On completion
`values.jsonl.gz` holds rows `[k,i,a,b,z]` in shard and record order.
`batches.json` binds the compressed and uncompressed hashes, source,
run metadata and batch checksums.

### Backups and restart

The Mac watcher uses a detached `screen` session. It checks for new
complete records every five minutes while awake and online, copies only
the new bytes and verifies each file against its remote prefix hash.
It retries connection errors after a minute. An atomic update of
`backup/mirror.json` records checked lengths and digests, including
those of open batches. A restore rechecks exactly these prefixes even
if the next transfer was interrupted. A single
mirror under `backup/runs/` avoids a succession of full snapshots.
Scratch files, the working mirror and logs under `backup/` are local
and excluded from Git. The two pilot values, release and launch
manifests are kept separately. A network interruption or closing
the Mac leaves the remote workers running.

If the watcher has exited, check `backup/watch.log` and the screen
list first. The following restarts the watcher and subsequent analysis.
The Mac does not automatically reopen the session on reboot. A new
watcher catches up from the previous local copies. Loss of Chatelet
storage would lose unfinished work and any records since the last
successful mirror. With intact remote storage the controller can
reuse complete lines written since the last mirror.

```sh
screen -dmS theta_d191 /bin/sh "$PWD/watch191.sh"
```

Use `python3 -B backup191.py sync` for a single transfer when no watcher
holds the local lock. `python3 -B backup191.py check` performs a clean
offline restore using the D187 and D189 input backups, the D187 archive,
the pilot receipts and the current D191 mirror. The recovery command
`python3 -B backup191.py restore --to NEW_DIRECTORY` keeps this tree.
It starts no processes on Chatelet. The restored controller lives in
`NEW_DIRECTORY/pivot_lift/theta_d191/` on a Linux host with Magma at
`/usr/local/bin/magma`. It requires a CPU limit of at least 86,400
seconds or unlimited CPU time. The launch wrapper sets 604,800.

Run `python3 -B storage191.py` for a fresh offline restore and
capacity estimate. The [first storage report](../results/theta_d191/storage-001.json)
uses the [preserved mirror inventory](../results/theta_d191/mirror-001.json).
The estimate includes a separate clean restore. It excludes growth
of unrelated files and operating system swap. The watcher pauses
transfers below 2 GiB free. Analysis requires 4 GiB free at startup.

The remaining launch instructions in this paragraph describe the original
eight-worker D191 deployment. For the current run use D192 above.
For a stopped run with the remote files intact, first check the log
and verify that the controller and its Magma processes have exited.
Then use `python3 -B chatelet191.py start --jobs 8 --log resume1.log`
with a fresh log name. Pass the same `--log` to `status`. A lock
protects against duplicate launches. Partial final lines are ignored.
Completed records are reused. Resolve a failed integrity check before
resuming. There is no automatic restart after a Chatelet reboot.
The original deployment used `chatelet191.py stage` then
`chatelet191.py start --jobs 8` with the earlier remote releases intact.
The optional `--first-only` stops after the first 32 new records.

### Offline analysis

The control tests use SageMath, NumPy and the C compiler with FLINT
and GMP headers and libraries in Sage's local prefix. The following
checks run without contacting Chatelet. The replay builds the D190
matrix pair on first use and caches its upper triangles locally.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B chatelet191.py verify
python3 -B archive191.py
sage -python -B -m unittest -v test_theta test_y test_187 test_188 test_189 test_190 test_191
sage -python -u controls191.py
sage -python -u reconstruct191.py --replay
sage -python verify191.py --local
```

Once the final archive is mirrored, `watch191.sh` runs
`sage -python -u reconstruct191.py` in the same directory. The command
can also be run manually after an interruption. It checks the complete
archive and all D187 reductions, computes `local257.json` and
`cubes.json`, checks the D190 matrices and writes `recognition.json`.
Exit code 2 from the reconstruction indicates an incomplete pair.
Review counts by degree, denominator allowances and examples before
spending more time on lifts. With complete reconstruction, the
determinant step checkpoints every 128 split primes. The result in
`polynomial257.json` uses ascending powers of the original unscaled
line sum. Coefficients are signed hexadecimal triples `[a,b,d]`
representing `(a+b*sqrt(2))/d`. The optional irreducible reduction
is in `irreducibility.json`. Run `sage -python verify191.py` to recheck
the coefficients, both local precisions and any reduction witness.
See the [D191 note](../../certificates/production-d191.md) for what the
checks can establish.

## D189 and D190

Read [the precision pilot](../../certificates/precision-d189.md) and
[the quadratic line functions](../../certificates/quadratic-d190.md).
Run this section from `dembele/pivot/theta`. The basic replay uses the
complete 213-digit D187 archive, the D188 results and the saved receipts.
The scripts compare existing outputs byte for byte. For a quick replay
omit the two slow matrix computations at 213 digits.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B pilot189.py verify
python3 -B pilot190.py verify
python3 -B cost190.py
sage -python trace_basis189.py 2 --save
sage -python trace_basis189.py 213 --save
sage -python quadratic190.py --save
sage -python fourier190.py
python3 -B bounds190.py
sage -python moments190.py 2 --save
sage -python moments190.py 213 --save
sage -python -m unittest -v test_theta test_y test_187 test_188 test_189 test_190
```

The two matrix scripts share the trace and polynomial routines. They
construct their columns separately. The files `matrices_2.json` and
`matrices_213.json` under `../results/theta_d189` and
`../results/theta_d190` contain checksums of the upper triangles and
of the polynomial coefficients. Full intermediate matrices are kept
in memory only. The new high-precision records are individual checks
of lifts. They cannot supply a new total trace on their own.
The cost script checks all four pilot records locally before computing
its estimates. It starts no jobs on Chatelet.

### Pilot receipts and backup

On Chatelet the tests use `two_remote_magma/pivot_lift/theta_d189`
and `two_remote_magma/pivot_lift/theta_d190`. For example,
`python3 -B pilot189.py status` reports the three original workers
and `python3 -B pilot190.py status` reports the 512-digit control.
In each case `fetch` collects closed, checked runs, `verify` is
offline and `prepare` and `start` would stage and launch new work
in a fresh directory. The D189 `model` command compares the remote
852-digit input with the original 213-digit model. The D187 controller
and model files are unchanged.

The 852-digit model has a second copy under
`../results/theta_d189/backup/`, excluded from Git. The D187 backup
holds the other inputs. On the machine with both copies, use
`python3 -B backup189.py check` to verify a temporary restore, or
`python3 -B backup189.py restore --to NEW_DIRECTORY` to rebuild the
two pilot packages, libraries, model and 16 torsion files. Neither
command launches any worker. The `fetch` mode can retrieve the
compressed 852-digit model from Chatelet and perform the same checks.

## D188 partition and local polynomial

[D187](../../certificates/trace-d187.md) finished on 15 December 2026.
The full archive of 3,855 records is in `../results/theta_d187/values.jsonl.gz`.
The [D188 note](../../certificates/grouping-d188.md) explains the evidence
for slopes 132 and 203. Results are in `../results/theta_d188/`.
The [local polynomial](../results/theta_d188/local257.json) has 258
coefficients in ascending order modulo 673^213.

The following replay needs no access to Chatelet. From the repository
root run the commands in order. The five main result files are written
only when absent. Existing files must agree with recomputation.

```sh
cd dembele/pivot/theta
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B verify187.py
sage -python recognition187.py ../results/theta_d187
python3 -B correlations188.py
python3 -B verify188.py
sage -python recognition188.py
python3 -B polynomial188.py
sage -python -m unittest -v test_theta test_y test_187 test_188
```

For a quick check on the saved moments and correlations, run
`python3 -B verify188.py` followed by `python3 -B polynomial188.py`.
These need only Python 3.11 and the local files. The first exhausts
the specified numerator range. The second goes back to the 3,855
values, recomputes the polynomial and checks its factors and first
three power sums. The slower `correlations188.py` step expands the
entire table and recomputes the 255 offsets and 136 order-17 sums.
The test suite uses NumPy and Sage. It includes a separate product
of all 257 linear factors and cyclic-shift checks modulo 673.

## D187 first trace at 213 digits

See the [D187 protocol](../../certificates/trace-d187.md). Run the commands
in this section from `dembele/pivot/theta`. The first command tests the
batch and reconstruction code locally, including two real 31-adic packets.
The remaining commands read status information on Chatelet.

```sh
sage -python -m unittest -v test_187
python3 -B chatelet187.py status
python3 -B chatelet187.py progress
python3 -B chatelet187.py audit
```

The remote directory is `two_remote_magma/pivot_lift/theta_d187`.
The two pilot logs are `pilot0.log` and `pilot15.log`. Each worker
keeps a separate directory under `runs/` with its input range, PID,
CPU limit, process output, one text line per lifted value, resource
measurements and a digest of the checked values. The main controller
uses a file lock. It can recover previously checked records on restart.
The audit reads complete lines from active batches as well as the closed
ones. It checks masks, residues and duplicate agreement without writing
to the remote run.

In an empty run directory the stages of `chatelet187.py` are `prepare`,
`pilot`, `stage`, and `start --jobs 20 --batch 16`. These write files
and start computations. To resume a stopped controller on the same
inputs after the old workers exit, use `start --log resume1.log` with a
fresh log name. Pass the same `--log` to `progress`. The large CPU limit
on the launch request is inherited by worker processes. The controller
automatically runs the trace, line sums and held-out tests after coverage
is complete.

The following commands collect available outputs, verify the assembled
run once complete, and repeat the lattice tests. The large transfer can
resume after interruption. The local files live in
`../results/theta_d187/`. The verifier can use `--fast` to skip the
full line recomputation. It starts from the saved Magma values.

```sh
python3 -B chatelet187.py fetch
python3 -B verify187.py
sage -python recognition187.py ../results/theta_d187
```

### Outage recovery

The instructions below document the controller and the earlier
3,703-record backup. For analysis after completion use the checked
full archive above, even when the remote host is unavailable.

If a connection to Chatelet is lost, check `progress` and `audit` when
access returns. A disconnected client leaves the detached jobs running.
After a host restart, the controller can reuse finished lines in
partially completed files if project storage survives. Start a new
controller with a fresh log name only after checking that the previous
controller and workers have exited. The calculation has no automatic
host reboot trigger.

The off-host copies in `../results/theta_d187/backup/` are local to the
workspace and excluded from Git. See `../results/theta_d187/backup.sha256`
for the recorded digests. The following commands fetch the lift inputs,
take a snapshot of complete lines without stopping Magma, and check a
restore in a temporary directory.

```sh
python3 -B backup187.py inputs
python3 -B backup187.py snapshot
python3 -B backup187.py check
```

For loss of remote storage, run `python3 -B backup187.py restore --to NEW_DIRECTORY`
on the machine holding the copies. The command takes the most recent
local snapshot and the inputs, reconstructs the relative layout, and
checks all masks and source hashes. It does not start work. On a Linux
host with Magma at `/usr/local/bin/magma`, Sage, sufficient resources and
an appropriate CPU limit, the restored controller is
`NEW_DIRECTORY/pivot_lift/theta_d187/campaign187.py`. It accepts
`--jobs` and `--batch`. The first two pilot receipts are preserved.
Other recovered lines pass through the same validation as interrupted
batches. The progress display counts closed batches separately, so
use the controller's initial coverage count for a restored run.

## Offline checks

The degree-17 verifier and pairing enumeration use Python 3.11 and its standard library. The verifier starts with the saved Magma values. It checks the alignment, scaled trace matrices, polynomial and isomorphism to the control field.

```sh
python3 -B dembele/pivot/theta/verify.py
python3 -B dembele/pivot/theta/pairing.py
```

The genus-64 line test and the complete test suite also use NumPy. Setting the BLAS thread count to one keeps the small matrix products inexpensive.

```sh
cd dembele/pivot/theta
python3 -B -m unittest -v test_theta test_y
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -B y_lines.py --check ../results/weil_y_lines_d186.json
```

The tests verify the agreement of one genus-64 value across precisions and include a schoolbook check of the accelerated cubic sums. The line test expands the 3,855 stored representatives using Frobenius and computes the second and third moments and rank for each of 136 candidates. Use `--limit 1` in place of `--check ...` for a quick test.

## Reconstruct the control

Start in the repository root. SageMath is needed for the small pilot, base-point calculations and the two reconstruction scripts. All inputs are local. Add `--save NEW.json` to `moments.py` or `--save-witness NEW.json` to `control_field.py` for fresh outputs.

```sh
sage -python dembele/pivot/theta/theta_pilot.py
sage -python dembele/pivot/theta/check_base.py
cd dembele/pivot
python3 -B theta/recognize.py results/weil_256* --compare results/weil_32_1_30.txt --hold 180 --powers 1
python3 -B theta/lines.py results/weil_256*
sage -python theta/moments.py results/weil_256*
sage -python theta/control_field.py results/weil_256* --hold 160 --verify-moments results/harbater_moments_d186.json
```

The polynomial is stored in ascending coefficient order in `results/harbater_moments_d186.json`. The witness in `results/harbater_witness_d186.json` is the image of the scaled generator in the control power basis, also in ascending order.

## Regenerate the underlying values

These steps require Magma. The computations used Chatelet. For C, from `dembele/pivot`, write `python3 -B theta/build.py` to a new Magma file and run it in that directory with the environment variables `PREC=32 FIRST=1 LAST=30 VERIFY=1`. Use `PREC=256 VERIFY=0` for the primary data. The builder takes the Newton routine from script 25 and extends the jets. The archived C inputs are in `results/c16_N1.m` and `results/c16_N2.m`.

The remote wrappers use the existing Chatelet configuration, check the remote input digests and pipe the code to Magma. The genus-64 runs also need the remote script-07, script-12 and script-16 archives. Commands below run from the repository root and print results or summaries. Add `--save` only in a checkout without the corresponding logs. It creates new files and refuses to overwrite existing ones.

```sh
python3 -B dembele/pivot/theta/run_chatelet.py 32 1 30 --verify
python3 -B dembele/pivot/theta/run_chatelet.py 256 1 3
python3 -B dembele/pivot/theta/run_y.py
python3 -B dembele/pivot/theta/run_y.py --pairing
python3 -B dembele/pivot/theta/run_y.py --shards 15
python3 -B dembele/pivot/theta/run_y.py --lift 5
```

For the rest of the C data use ranges covering 4 through 30 in groups of at most three. For Y the finite-field files are numbered 0 through 15 and the wrapper accepts a list of shard numbers. The lift benchmark uses only the first record of file 0 at precision 2, 5, 32 or 213. It does not run a full high-precision computation.
