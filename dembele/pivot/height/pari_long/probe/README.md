# Where PARI runs out of stack on pass eight

**24 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3).**
Both `polredbest` and `polredabs` convert a real embedding matrix to
integers before integer LLL starts. We reproduced a stack failure during
this conversion and avoided it by changing which matrices stay in
memory. **The reproduction uses the degree-514 power order at 5,760
bits.** The full ring of integers needs a separate test at 935,040 bits.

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
cp dembele/pivot/height/pari_long/probe/*.{sh,py,gp} "$work/src/"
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

The key next observation is whether the full run prints `STACK discard-G`
and later `STACK returned-from-LLL`. The first means the conversion
finished. The second means the call to integer LLL returned. Neither
establishes a new equation or a global minimum.
