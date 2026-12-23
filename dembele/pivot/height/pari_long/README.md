# Long PARI trials on the pass-eight generator

On 23 December 2026 we started a comparison for
[issue 3](https://github.com/michaelmusty/two/issues/3). Both commands
use the same [centered equation](../../results/height/projected/pass8/centered.json)
$H$ of degree 514. This lets us see whether PARI reaches LLL and how
much further it gets with a larger memory budget.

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

## Estimating the first embedding precision

The [precision check](precision.gp) reads a completed basis. Write
each element as an integer polynomial divided by its least positive
denominator. Let $b$ be the largest bit length among the numerator
coefficients and $r$ the nonnegative part of the base-two logarithm
of Fujiwara's root bound for $H$. For $n=514$, PARI starts with
$n+32$ bits and adds $\lfloor nr+b+\log_2 n\rfloor$ guard bits,
rounding each term up to a multiple of 64. This is an estimate
until the first LLL message confirms the precision. The script
also reports the size of $n^2$ real mantissas at that precision.
Peak memory depends on retained precision, temporaries and copies.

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
  the embeddings. The first `get_red_G: starting LLL` message marks
  that transition. Later `chk_gen_init` messages in `polredabs`
  concern the generator search. See the [source notes](../../../../REFERENCES.md#pari-on-the-pass-eight-equation).
* GP writes `polynomial.gp` and `candidate.bin` before checking the
  map. If verification is interrupted, retain both files for review.
  A verified reduction receipt requires a monic integral polynomial
  $g$ of degree 514 and an exact identity $H(a)=0$ for the returned
  element $a$ modulo $g$. Irreducibility of $H$ and equality of
  degrees then give an isomorphism. The `polredabs` stage also checks
  the [777-bit bound](../polredabs-bound.md).
* `verified` in a reduction receipt covers these checks. Compare
  any new candidate with the [certified pass-eight length](../followup.md#equations-and-maps).
  `polredbest` can return the input. For a canonical result we still
  require a reproducible global minimum and PARI's tie comparisons.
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
files. The watcher has a 72-hour limit, a 2 GiB limit per file and
keeps 15 GiB free locally. It requires the existing CoCalc connection
and an awake client. The ignored directory
`dembele/pivot/results/height/pari8/backup/<run>` holds the copies.

To restore a completed order on a compatible Châtelet installation,
prepare the same input and scripts in a fresh directory. Copy
`order.json` and the directory named by its `work` field, preserving
the name and `basis.bin`. Copy any completed reduction receipts and
their directories the same way. Run the controller to continue.
Use binary files only from a trusted run with the same PARI build.
