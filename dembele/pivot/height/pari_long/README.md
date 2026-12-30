# Long PARI trials on the pass-eight generator

On 23 December 2026 we started a comparison for
[issue 3](https://github.com/michaelmusty/two/issues/3). Both commands
use the same [centered equation](../../results/height/projected/pass8/centered.json)
$H$ of degree 514. This lets us see whether PARI reaches LLL and how
much further it gets with a larger memory budget.

**28 December.** The [72-hour `polredbest` trial](probe/README.md#outcome-of-the-72-hour-trial)
timed out at 1,860,160 working bits in QR. It returned no equation.
The [pass-twelve record](../followup.md#projected-passes-ten-through-twelve)
comes from a separate search in the portable basis.

**26 December.** The [comparison in two other bases](conditioning.md)
explains the repeated increases in QR precision. In the coordinates
of the portable order both integer LLL calls took under two minutes.
The [candidate checks](conditioning.md#what-the-two-reductions-tried)
give the same best $T_2$ as pass eight.
The [separate enumeration test](enumeration.md) starts with the
completed portable reduction. Its recorded order leaves at least
$2^{635}$ partial assignments below the bound for any generator.

| Earlier attempt | Input | Observation |
|---|---|---|
| `polredabs` | [Dual](../../results/height/dual/try_abs.rc) and [primal](../../results/height/primal/try_abs.rc) LLL equations | Both reached the [30-minute deadline](../run.sh) with an 8 GiB address limit and a [4 GB PARI stack limit](../gprc). |
| `rnfpolredbest` | [BKZ-40](../../reduce/results/logs/n03_bkz40.log) and [BKZ-60](../../reduce/results/logs/n03_bkz60.log) | Both exhausted a 16 GB PARI stack before LLL, after 8,631 and 4,791 seconds respectively. |
| `nfbasis` alone | [BKZ-40](../../reduce/results/logs/n04_bkz40.log) | The order already had the field discriminant after 777 seconds. |

The [earlier diagnosis](../../reduce/README.md#why-the-literal-approach-fails)
explains the cost of evaluating a basis in power coordinates. The
[existing integral basis](../relative-order.md) uses the original
generator and relative coordinates. Here we want one that PARI can
read directly with the absolute polynomial $H$.

## Measuring the index

Even with only 3,399 bits in its largest coefficient, $H$ gives a
power order of index $I$ with 929,274 bits. To repeat the measurement
on Châtelet with `centered.json` in the working directory, use

```sh
sage -python - <<'PY'
import json
from sage.all import ZZ, PolynomialRing
with open("centered.json") as f:
    data = json.load(f)
H = PolynomialRing(ZZ, "x")([ZZ(c) for c in data["coefficients"]])
d = abs(H.resultant(H.derivative()))
I = (d >> 2913).isqrt()
assert d == (I**2 << 2913)
print(d.nbits(), d.valuation(2), I.nbits(), I.valuation(2))
PY
```

The four outputs are `1861461 2925 929274 6`. This measures the
index. Individual basis denominators depend on the basis. The first
stage records their actual maximum bit length.

## The pass-eight order

The [order computation](../../results/height/pari8/order.log)
finished on 23 December after **591.2 seconds** on Châtelet.
It gave discriminant $2^{2913}$. The [receipt](../../results/height/pari8/order.json)
records 710.39 CPU seconds, peak resident memory of 2,856,424 KiB
and a 120,541,193-byte checkpoint. The [samples](../../results/height/pari8/usage.jsonl)
use KiB for memory sizes. The published log abbreviates one large
cofactor and omits a private path. The receipt hashes refer to the
original files. The binary can be regenerated with `--order-only`.

The [basis check](../../results/height/pari8/precision.log) verifies
triangularity and reciprocal leading coefficients. There are 512
initial powers of the generator. The elements of degrees 512 and 513
have denominators $2$ and $I/2$, respectively. The latter denominator
has 929,273 bits. Their product has 929,274 bits and valuation 6 at 2,
as in the independent resultant calculation. This implies a
[new restriction on rational changes of generator](../power-degree.md#the-last-rational-power-for-pass-eight).

## Estimating the first embedding precision

The [precision check](precision.gp) reads a completed basis. Write
each element as an integer polynomial divided by its least positive
denominator. Let $b$ be the largest bit length among the numerator
coefficients and $r$ the nonnegative part of the base-two logarithm
of Fujiwara's root bound for $H$. For $n=514$, PARI starts with
$n+32$ bits and adds $\lfloor nr+b+\log_2 n\rfloor$ guard bits,
rounding each term up to a multiple of 64. The script
also reports the size of $n^2$ real mantissas at that precision.
Peak memory depends on retained precision, temporaries and copies.

For pass eight the [measurement](../../results/height/pari8/precision.log)
gives $b=929272$ and $r$ about 10.0604. The first LLL message confirmed
the prediction of 935,040 bits, including 934,464 guard bits. One dense
matrix of real mantissas at that precision would occupy 28.76 GiB.

## The first LLL attempt

On 24 December 2026, `polredbest` [reported `e_STACK`](../../results/height/pari8/polredbest.log)
after announcing the start of LLL and growing the PARI stack to
76 GiB. It returned no equation. The [receipt](../../results/height/pari8/polredbest.json)
records 41,650.62 seconds of wall time and 79,939,112 KiB
(76.24 GiB) peak resident memory. The log omits file handling
messages. Its receipt gives the hashes of the original files.

The [last one-minute sample](../../results/height/pari8/polredbest-usage.jsonl)
showed only 29.28 GiB at 01:53:15 UTC, about 21 seconds before the
controller recorded the exit. The peak reported by the operating
system captures a spike that the samples missed. Use that peak
when planning memory for another run. Extending the time limit
alone would leave the same stack ceiling.

`polredabs` loaded the same basis after the first run ended at
01:53 UTC. Both commands [share the initial LLL step](../../../../REFERENCES.md#pari-on-the-pass-eight-equation).
The log does not identify the allocation that failed or establish
how much memory would suffice to finish. A [separate build](probe/README.md)
reproduced the failure in the conversion to integers with a smaller
precision budget. It also tested a change that preserves the resulting
integer matrix and reduces the number of simultaneous copies.

## The stock polredabs result

On 24 December 2026, [`polredabs`](../../results/height/pari8/polredabs.log)
also exhausted its 76 GiB PARI stack. The [receipt](../../results/height/pari8/polredabs.json)
records 41,675.36 seconds of wall time, 24.74 seconds longer than
`polredbest`. Neither stock command returned a polynomial.

The [one-minute samples](../../results/height/pari8/polredabs-usage.jsonl)
ended at 29.28 GiB. The [faster sampling](../../results/height/pari8/polredabs-observe.jsonl)
captured the short spike. Times are UTC when the observer noticed
each log message, and memory is for the whole GP process.

| Message | Time | Peak resident memory so far |
|---|---|---:|
| `starting LLL` at 935,040 bits | 13:28:04.082 | 57.93 GiB |
| Stack grew to its ceiling | 13:28:04.887 | 61.35 GiB |
| `e_STACK` | 13:28:08.411 | 76.24 GiB |

This is consistent with the [matrix copy observed in the smaller
test](probe/README.md#reproducing-the-allocation). The stock logs
do not identify the failing C call. At 13:28:11 UTC the controller
started the [compact retry](probe/README.md#full-precision-retry)
on the same maximal order. It saved the 935,040-bit roots at
23:05 UTC. Their 60,224,969-byte checkpoint was copied to the Mac
and verified by SHA-256.

The [compact trial](probe/README.md#full-precision-retry) passed the
conversion and timed out during integer LLL. The separate
[72-hour trial](probe/README.md#monitoring-the-72-hour-trial) reuses
the same basis and roots. It adds progress reports and shares work
on QR factorizations across CPU cores. The stock limits below still
apply to the original three-stage driver.

## What the controller does

[driver.py](driver.py) starts a fresh PARI/GP 2.17.4 process for
each row. [stage.gp](stage.gp) checks $H=U^2-2V^2$ against the
relative equation. The controller checks the input SHA-256 first.

| Stage | Wall time limit | PARI stack limit | GP threads |
|---|---:|---:|---:|
| `nfbasis([H,500000],&dK)` | 2 h | 64 GiB | 4 |
| `polredbest(Q,1)` | 24 h | 76 GiB | 1 |
| `polredabs(Q,1)` | 24 h | 76 GiB | 1 |

The two reduction budgets are independent. Each receives $Q=[H,B]$
if the order stage saved a basis $B$ with discriminant $2^{2913}$.
This test suffices because the discriminant of a suborder equals the
[field discriminant](../../../certificates/field-d193.md) times the
square of its index. The controller hashes the file and each new GP
process checks its polynomial and discriminant. If the order attempt
times out or fails, both commands take $Q=H$ directly. The second
always starts from pass eight, regardless of the first answer.

The controller limits its own address space to 1 GiB and that of the
one GP process to 79 GiB. If Linux reports less than 12 GiB available
memory or the working filesystem has less than 20 GiB free, the
controller stops the queue. `usage.jsonl` samples resident memory,
the high water mark and virtual size in KiB about once a minute.
A large initial virtual allocation is expected. Each receipt records
wall and CPU seconds, peak resident KiB, exit status, any timeout
and hashes of the outputs.

## Reading a result

* `BASIS LOADED` confirms reuse. Each command still has to evaluate
  the embeddings. The first `get_red_G: starting LLL` message precedes
  the [conversion to integers](probe/README.md#reading-the-source).
  Later `chk_gen_init` messages in `polredabs`
  concern the generator search. See the [source notes](../../../../REFERENCES.md#pari-on-the-pass-eight-equation).
* GP writes `polynomial.gp` and `candidate.bin` before checking the
  map. If verification is interrupted, retain both files for review.
  A verified reduction receipt requires a monic integral polynomial
  $g$ of degree 514 and an exact identity $H(a)=0$ for the returned
  element $a$ modulo $g$. Irreducibility of $H$ and equality of
  degrees then give an isomorphism. The `polredabs` stage also checks
  the [original 777-bit bound](../polredabs-bound.md). Apply the
  [new 752-bit limit](../canonical220.md) to any future result.
* `verified` in a reduction receipt covers these checks. Compare
  any new candidate with the [certified pass-eight length](../followup.md#equations-and-maps).
  `polredbest` can return the input. For a canonical result we still
  require a reproducible global minimum and the [sign choice](../canonical220.md#what-remains-of-the-tie-breaking).
  Neither a timeout nor a memory error proves an exclusion.

## Replay and recovery

Use a private directory on Châtelet with Python 3.10 or later,
Linux `prlimit`, `stdbuf` and the pthread build of GP. From the
repository root on that machine, prepare a fresh run with

```sh
umask 077
run=$(mktemp -d pari8.XXXXXX)
mkdir "$run/src" "$run/test"
cp dembele/pivot/height/pari_long/{driver.py,stage.gp,precision.gp} "$run/src/"
cp dembele/pivot/results/height/projected/pass8/centered.json "$run/"
cd "$run"
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
(cd test && python3 -B ../src/driver.py --test)
```

The test reduces $x^4-8$ to $x^4-2$ twice, with $a=x^3$ in the
new field. A second invocation keeps the completed stages. On
Châtelet we also copied the test basis to the client, restored it
in another directory and reran both commands. Appending one byte
to the checkpoint caused the controller to reject it. The precision
estimate matched the first LLL message at 128 bits on this example
and 448 bits on the rescaled equation $x^4-2^{363}$.

For the full run, check the inherited CPU limit with `ulimit -t`. The CoCalc
request that starts the controller uses `--timeout 604800` because
the request timeout also sets this limit. In the prepared directory
with `GP` set as above, start or resume with

```sh
nohup nice -n 10 python3 -B -u src/driver.py </dev/null >>controller.log 2>&1 &
echo "$!" >controller.pid
```

`--order-only` stops after setup. Once the controller has verified
the basis file, the separate diagnostic can be run from the run
directory with

```sh
work=$(python3 -c 'import json; print(json.load(open("order.json"))["work"])')
(cd "$work" && "$GP" -fq -s 256M -D parisizemax=1G -D recover=0 ../src/precision.gp </dev/null)
```

A lock prevents overlapping controllers. A restart keeps completed
stage receipts, including
timeouts and ordinary failures. To retry a finished stage with a
different budget, preserve the first run and use a fresh directory.
A process interrupted by a reboot has to start its current stage over.
PARI provides no internal checkpoint here.

The optional [local watcher](backup.py) takes the private run directory
name under `two_remote_magma/paper_reduce`. It copies diagnostic tails
every four minutes and checks SHA-256 on completed files, including
the binary basis and any returned maps. Transfers resume from partial
files. The watcher runs for up to 72 hours for the stock queue and
96 hours with `--compact`. It sets a 2 GiB limit per file and
keeps 15 GiB free locally. It requires the existing CoCalc connection
and an awake client. The ignored directory
`dembele/pivot/results/height/pari8/backup/<run>` holds the copies.

To restore a completed order on a compatible Châtelet installation,
prepare the same input and scripts in a fresh directory. Copy
`order.json` and the directory named by its `work` field, preserving
the name and `basis.bin`. Copy any completed reduction receipts and
their directories the same way. Run the controller to continue.
Use binary files only from a trusted run with the same PARI build.
