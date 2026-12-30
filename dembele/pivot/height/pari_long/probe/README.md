# Where PARI runs out of stack on pass eight

**24 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3).**
Both `polredbest` and `polredabs` convert a real embedding matrix to
integers before integer LLL starts. We reproduced a stack failure during
this conversion and avoided it by changing which matrices stay in
memory. **The reproduction uses the degree-514 power order at 5,760
bits.** The [full-precision retry](#full-precision-retry) also completed
the conversion on the maximal order at 935,040 bits. The 24-hour
limit expired during integer LLL. The [next trial](#monitoring-the-72-hour-trial)
records progress inside the call.

## Reading the source

The [PARI Group's 2.17.4 source](https://pari.math.u-bordeaux.fr/pub/pari/unix/pari-2.17.4.tar.gz)
is the version on Châtelet. These line numbers refer to the original
files in `src/basemath`. The [instrumentation](instrument.py) checks
the hashes of the three files containing the main calls.

| Where | Operation |
|---|---|
| `base1.c` lines 2537 and 2890 | `polred_aux`, used by `polredbest`, and `polredabs_i` both call `polred_init`. |
| `base1.c` lines 2458 and 1941 | `set_LLL_basis` calls `get_red_G` for a field with nonreal embeddings. |
| `base1.c` lines 1645–1740 and 1901 | `make_M_G` constructs the complex embeddings $M$ and the real matrix $G$. The call uses the full guard precision. |
| `base1.c` lines 1904–1906 | The message `starting LLL` is printed just before `lllfp`. |
| `lll.c` lines 2685–2702 | In this case `lllfp` passes `RgM_rescale_to_int(G)` to `ZM_lll`. The conversion must return before integer LLL can start. |
| `polarit2.c` lines 2315–2356 | PARI scans all entries for a common binary shift, calls `gmul2n` on the whole matrix, then `grndtoi` on its result. |

For real entries, `gmul2n` in `gen1.c` calls `shiftr`, which copies
the mantissa in `src/kernel/none/level1.h`. The complex and real
matrices are still on the PARI stack when this shifted copy is built.
The integers also need space.

In the [stock run](../README.md#the-first-lll-attempt) a dense
$514$ by $514$ matrix of real mantissas at the reported precision
would take 28.76 GiB. Three such arrays would take about 86 GiB,
already beyond the 76 GiB stack. This is a size estimate. The first
column is exact, some entries share storage, and per-entry precision
can vary. The stock log identifies the last message before failure.
It gives no C backtrace. The experiment below locates the failure
in the scaled reproduction.

## Reproducing the allocation

[storage.gp](storage.gp) keeps the [same polynomial](../../../results/height/projected/pass8/centered.json)
and uses its powers $1,\alpha,\ldots,\alpha^{513}$. The first 512 are
also in the [maximal-order basis](../README.md#the-pass-eight-order).
Replacing the last two removes the large numerator that forced
the extra precision. **This is a storage test only.** It stops before
`ZM_lll` and cannot supply a reduced polynomial for the field.

The reference path separates the original expression into calls
with logging between them. The compact path does the following.

1. After building $G$, copy the entries it borrows from $M$ and
   reclaim the space used by $M$. Keep the roots.
2. Use the same scan of the whole matrix for the common binary shift.
   Shift and round each column using PARI's existing routines, then
   release just that column's temporary storage.
3. Release $G$ before entering `ZM_lll`. The integer reduction routine
   in `lll.c` is unchanged. No precision or LLL parameters change
   between the two paths for a given input.

The [measurements](../../../results/height/pari8/probe/storage.log)
below are live PARI stack bytes divided by one million. They are
snapshots at specific lines, distinct from OS peak resident memory.

| Point in the conversion | Reference, MB | Compact, MB |
|---|---:|---:|
| After $M$ | 201.8 | 201.8 |
| After $G$ | 397.2 | 397.2 |
| Before the shift | 397.2 | 199.3 |
| After shifting the entire matrix | 593.8 | No full copy |
| Integer matrix just built | 847.2 | 452.8 |
| Ready for integer LLL | 847.2 | 256.6 |

At a 1,536 MiB stack limit both conversions returned. At **480 MiB**
the reference path threw `e_STACK` between the messages immediately
before and after `gmul2n`. The compact path succeeded. Stock GP
compared all 264,196 integer entries of both compact results with the
reference result by exact equality. The test uses the decoded matrices
because PARI's binary serialization can differ for equal values.

The [small-field controls](controls.gp) ran both reductions on 12
fields of degrees 3 through 16. Each returned map passed exact
substitution. Stock GP, the reference path and the compact path gave
[the same equations and maps](../../../results/height/pari8/probe/controls.log)
with [matching output hashes](../../../results/height/pari8/probe/controls.sha256).
A second build with a root checkpoint repeated those tests. In the
[degree-514 checkpoint test](../../../results/height/pari8/probe/restore.log)
the matrix before and after restoring the roots also agreed with
the first reference result. A quartic test rejected roots saved for
another equation.

## Replay on Châtelet

Use a fresh directory with a copy of a compiled 64-bit Linux
PARI 2.17.4 pthread build. The following Bash commands start from
the repository root on Châtelet. `stock` denotes the source tree
including its build objects. `previous` denotes an existing run of
the [original protocol](../README.md#replay-and-recovery) with the
pass-eight input and a successful order stage.

```bash
set -eu
umask 077
stock="$HOME/two_remote_magma/reduce_poly/sw/pari-2.17.4"
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
previous="$HOME/two_remote_magma/paper_reduce/pari8.PSJlkL"
work=$(mktemp -d "$HOME/two_remote_magma/paper_reduce/pari8.XXXXXX")
mkdir "$work/src"
cp dembele/pivot/height/pari_long/{driver.py,stage.gp} "$work/src/"
cp dembele/pivot/height/pari_long/probe/*.{sh,py,gp,inc} "$work/src/"
cp dembele/pivot/results/height/projected/pass8/centered.json "$work/"
cd "$work"
bash src/build.sh "$stock"
bash src/controls.sh
bash src/roots.sh
order=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["work"])' "$previous/order.json")
bash src/storage.sh "$previous/$order/input.gp"
```

[build.sh](build.sh) copies the source and objects and relinks the
library privately. The installed GP and its libraries are untouched.
[controls.sh](controls.sh) checks the small-field outputs.
[roots.sh](roots.sh) checks save, restore and rejection.
[storage.sh](storage.sh) uses fresh directories for the two limits.
The [build hashes](../../../results/height/pari8/probe/build.sha256)
identify the checkpoint build used for the retry. The original archive
on Châtelet has SHA-256
`02651d99c391007d384b3fadbc20abc6916b77036f9e496c99e9ce8688ca4b53`.

To repeat the degree-514 checkpoint comparison after the storage test,
use its single `storage.*` directory from the same workspace.

```bash
set -euo pipefail
d=$PWD/build/Olinux-x86_64
input="$previous/$order/input.gp"
ref=$(realpath storage.*/reference-1536/integer.bin)
for step in save load; do
  mkdir "$step"
  (
    cd "$step"
    ln -s "$input" input.gp
    if [[ $step == save ]]; then
      export PARI8_CHECKPOINT=1
    else
      export PARI8_RESTORE="$PWD/../save/roots.bin"
    fi
    ulimit -c 0
    ulimit -v 4194304
    LD_LIBRARY_PATH="$d" PARI8_SAVE=1 PARI8_MODE=compact \
      timeout 600 "$d/gp-dyn" -fq -s 32M -D recover=0 -D nbthreads=1 \
      -D parisizemax=503316480 ../src/storage.gp </dev/null
  )
done
REF="$ref" "$GP" -fq -s 32M -D recover=0 -D parisizemax=1600000000 <<'GP'
z=read(getenv("REF"));
check(n)=if(read(n)===z,print("EQUAL ",n),error("different matrix"));
check("save/integer.bin");
check("load/integer.bin");
quit
GP
```

## Full-precision retry

**25 December 2026 UTC.** The modified `polredbest` completed the
conversion on the pass-eight integral basis at the original precision.
The [observer trace](../../../results/height/pari8/probe/full-conversion.jsonl)
continues through the timeout. Times are when the observer first saw
the messages. The two memory columns distinguish live PARI stack data
from the resident memory of the whole GP process.

| UTC | Step | Live stack, GiB | Resident, GiB |
|---|---|---:|---:|
| 01:02:07 | Complex embeddings ready | 29.05 | 29.40 |
| 01:02:17 | Real matrix ready | 57.64 | 57.98 |
| 01:02:19 | Complex matrix released | 28.88 | 57.99 |
| 01:02:28 | Integer matrix ready | 57.69 | 57.99 |
| 01:02:30 | Real matrix released | 28.98 | 57.99 |

Releasing the complex matrix made its stack space available for the
integer matrix. The process kept those pages resident. The peak
through conversion was 57.99 GiB under the same limits that stopped
[both stock runs](../README.md#the-stock-polredabs-result). This
measurement covers only the preparation of the integer input.

The [GP log](../../../results/height/pari8/probe/polredbest.log)
records `STACK discard-G` before the call to `ZM_lll`. The call
had yet to return when the controller sent SIGTERM at 13:28:11 UTC,
about 12 h 26 min later. The [receipt](../../../results/height/pari8/probe/polredbest.json)
reports a 24-hour timeout, peak resident memory of 64.82 GiB and
no candidate. PARI raised its stack capacity to 76 GiB at 11:58 UTC
without reporting a stack error. The trace gives no estimate of
the remaining work inside LLL.

[retry.py](retry.py) waits for the stock queue's lock, then requires
two checked stock logs reporting `e_STACK` without a candidate or
timeout. It verifies the input, order file and private build. Only
then does it start one `polredbest` on the saved maximal order with
the [original limits](../README.md#what-the-controller-does). It
does not enable the early stop used by the storage test.

To start the retry once in the fresh workspace, with a sufficiently
large inherited CPU limit as in the original protocol, use

```sh
nohup nice -n 10 python3 -B -u src/retry.py "$previous" </dev/null >>controller.log 2>&1 &
echo "$!" >controller.pid
```

The new controller writes `roots.bin` atomically after root finding.
The [backup client](../backup.py) takes the new run's directory name
and `--compact --watch`. It can copy the completed roots while GP
runs. For recovery in a fresh workspace use `--restore PATH --sha256 HASH`
on `retry.py` with a trusted file from the same build and its expected
digest from `roots.json`. The loader also checks the polynomial, real
signature, requested precision and number of roots. A root checkpoint
does not save a partially completed LLL computation.

For a future run, `STACK returned-from-LLL` will mark the return
from integer LLL. The field map and global minimum would still
need separate checks.

## Monitoring the 72-hour trial

On 25 December the [monitored trial](../../../results/height/pari8/probe/profile-start.json)
started on Châtelet at 16:36:19 UTC, with a deadline of
16:36:19 UTC on 28 December. GP reported `BASIS LOADED` and
`ROOTS restored at 935040 bits`. See the
[build hashes](../../../results/height/pari8/probe/profile-build.sha256)
and [source notes](../../../../../REFERENCES.md#pari-reduction-progress).

The 24-hour run did not tell us which part of `ZM_lll` was using the
time. The [additional instrumentation](profile.py) separates the
rank computation, the initial QR decision, the successive precision
requests in FLATTER and PARI's later reduction passes. We use
`ZM_lll(z,0.99,LLL_KEEP_FIRST)` as before. The reduction still starts
from the maximal order with the full 935,040-bit root data.

The [QR implementation](qr.inc) streams the integer input one column
per worker, avoiding a second dense matrix of floating-point inputs.
Workers use PARI's `RgC_gtofp` and `ApplyQ` in the original order for
each column. The main thread consumes completed columns in order,
forms each reflector and publishes it to the waiting workers. It
reclaims temporary sums in the norm calculation and releases the
initial QR data as soon as PARI chooses the reduction path. The
triangular result of a large dynamic QR stays on the PARI stack
during compaction to avoid a second allocation on the heap.

GP still has one ordinary thread. For square QR inputs of dimension
at least 128 the private build uses up to seven additional threads,
with fixed PARI stacks totalling at most 1.5 GiB. The worker count
falls at high precision. If even one worker would exceed that budget,
the call falls back to PARI's original QR path. GP's 79 GiB address
limit includes the workers. The main stack ceiling remains 76 GiB.
The controller retains the 12 GiB available RAM and 20 GiB free
disk guards.

### Outcome of the 72-hour trial

The [controller receipt](../../../results/height/pari8/probe/profile-end.json)
records a timeout at 16:36 UTC on 28 December. **No polynomial
or field map was returned.** The first FLATTER iteration was
still choosing the precision for QR.

| UTC | Event |
|---|---|
| 26 December 08:14:04 | QR began at 1,122,560 working bits. |
| 28 December 12:59:53 | [All 514 columns finished](../../../results/height/pari8/probe/profile-events.log#L960-L964) after 52 h 45 min 49 s. PARI requested 1,860,115 bits and started a new pass at 1,860,160 working bits. |
| 28 December 16:31:35 | [Last recorded column](../../../results/height/pari8/probe/profile-events.log#L1028) was 87 of the new pass. |
| 28 December 16:36:22 | The controller finished after enforcing the 259,200-second wall limit. |

Each of the two final passes used a single QR worker. Peak RSS was
65.29 GiB and the samples recorded no swap use. The column counts
in the log are progress markers. A restart can reuse the basis and
roots, but would repeat the QR work.

The [event file](../../../results/height/pari8/probe/profile-events.log)
contains all 1,028 `P8` lines of the original GP log. The receipt
omits machine paths, process ID and command. It includes the hashes
of the original log and usage samples, the hash of the event file
and the largest swap sample. The local copies of both original files
matched the remote hashes.

### Checks before launch

The [comparison script](check_qr.sh) checks the success flag,
squared norms, reflectors and triangular factors against the
original `QR_init`. It compares every nonzero mantissa. A real
zero must have the same length and exponent. PARI leaves its
unused mantissa words unwritten. A test of the entire reduction on
128 orthogonal columns with unequal lengths then checks the
unimodular transformation against stock GP.

The [recorded checks](../../../results/height/pari8/probe/profile-checks.log)
include 514-column comparisons at 576, 1,600 and 5,760 bits on
the power order. The zero matrix and a matrix with a zero column
gave the expected failure flags. The 935,040-bit comparison used
only seven columns. The quartic trial rejected an invalid root hash
and verified the field map after a correct restore. The small-field
suite again produced 24 exact matches.

On the 514-column test matrix, seven workers took 4.289 seconds
at 1,600 bits and 30.059 seconds at 5,760 bits. These timings exclude
input and the reference check. The separate eight-worker comparison
at 5,760 bits took about 26 seconds for QR followed by 169 seconds
for the serial reference and comparison. The smaller order and the
changing precisions limit what this says about a full run.

### Reading progress

Each `P8` line gives Unix time in seconds, the event, dimension
`n`, two event-specific integers and main stack bytes. The following
table explains the most useful pairs.

| Event | `a` | `b` |
|---|---|---|
| `embedding` | Rows evaluated | Number of real places and conjugate pairs |
| `rank-end` | Rank | Unused |
| `flatter-selected` | 1 if selected | Rank |
| `flat-start`, `flat-done` | Iteration | Previous or current drop |
| `dynamic-qr` | Requested bits | Bits rounded to a word |
| `qr-begin` | Bits | Worker count |
| `qr-column` | Columns completed in this QR | Bits |
| `qr-end` | Bits | PARI success flag |
| `precision` | Current bit budget | Estimated bits required |
| `column` | Furthest column reached in the current reduction pass | Zero vectors so far |
| `fast-end`, `heuristic-end`, `dpe-end`, `proved-end` | Precision parameter when applicable | Return code |

The dimension can change during recursion. Columns take unequal
time, a precision increase can restart QR, and a reduction pass can
revisit columns. A count out of 514 measures one pass only. The
controller also samples cumulative CPU seconds across all threads,
resident memory and swap use once a minute.

### Repeating the monitored trial

Use the [fresh workspace setup](#replay-on-châtelet) through the
`cd "$work"` step. Set `roots` to the absolute path of the trusted
pass-eight `roots.bin` and `test_matrix` to an `integer.bin` from
the smaller [storage experiment](#reproducing-the-allocation).
Build and check the private library on Châtelet.

```sh
bash src/build.sh "$stock" --profile
PARI8_PROGRESS=1 PARI8_QR=7 PARI8_QR_CHECK=1 bash src/controls.sh
PARI8_PROGRESS=1 PARI8_QR=7 PARI8_QR_CHECK=1 bash src/roots.sh
bash src/check_qr.sh "$test_matrix"
```

For the launch use a CoCalc request with `timeout=2100000` and a
separate short socket timeout. The inherited CPU allowance counts
all threads together. The controller uses a separate monotonic
deadline of 259,200 seconds. It only launches `polredbest`. The
stock queue and its receipts must still be available at `previous`.

```sh
digest=e09cee36a9d4c29c098ea53ef3482bd0d47f8516efa7e23c2eb118d7963222cf
nohup nice -n 10 python3 -B -u src/retry.py "$previous" --profile \
    --restore "$roots" --sha256 "$digest" </dev/null >>controller.log 2>&1 &
echo "$!" >controller.pid
```

After `active.json` appears, start the [observer](observe.py) in
the same directory.

```sh
nohup nice -n 15 python3 -B -u src/observe.py </dev/null >polredbest-observe.jsonl 2>observe.err &
echo "$!" >observe.pid
```

On the Mac run the [backup client](../backup.py)
with the new directory name and `--compact --watch`. It copies
diagnostics while the job is active and checks completed files
against their hashes. Keep the original roots backup. The QR and
LLL progress messages do not contain enough data to resume a pass.
