#!/bin/bash
# Run after replay_portable.sh order and replay_torsion.sh. Use a new output directory.
set -euo pipefail
[[ $# -eq 3 ]]
here=$(cd "$(dirname "$0")" && pwd)
order=$(cd "$1" && pwd)
places=$(cd "$2" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
(cd "$order" && sha256sum -c verified.sha256)
grep -Fxq 'Errors below 2^-100 in every coordinate of every embedding' "$places/verify.log"
cmp "$order/portable.bin" "$places/portable.bin"
mkdir "$3"
cd "$3"
ln -s "$order/portable.bin" "$places/places.bin" .
sed -n '/^proposal(p)/,/^writebin("theta2.bin"/p' "$here/torsion_forms.gp" > theta_action.gp
run_gp() {
    "$gp" -q -s 768M -D recover=0 -D nbthreads=1 "$here/$1.gp" </dev/null > "$1.log" 2>&1 ||
        { tail -12 "$1.log"; return 1; }
    cat "$1.log"
    grep -Fxq "$2" "$1.log"
}
sage -python -B "$here/line_pairs.py"
run_gp mixed_prepare 'Verified 257 independent relative trace tests at 213 digits'
run_gp line_recover 'Verified exact square'
sha256sum pairs.gp
run_gp line_sizes 'Any nonzero quadratic coefficient forces T2 greater than 2^1502'
run_gp mixed_span 'Verified saturated minima'
grep -Fxq 'Squared length in [30449177467,30449177468] times 10^234' mixed_span.log
echo 'Verified the minimum on the full line-pair span'
