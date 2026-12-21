#!/bin/bash
# bash run_relative.sh benchmark WORKDIR
# bash run_relative.sh field WORKDIR PASS10_DIRECTORY
# Run with PARI 2.17.4 (GP may override the executable) on Chatelet.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
gp=${GP:-gp}
mode=$1
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
case "$mode" in
    benchmark) test "$#" -eq 2 ;;
    field) test "$#" -eq 3; base=$(cd "$3" && pwd) ;;
    *) echo "Expected benchmark or field" >&2; exit 2 ;;
esac
mkdir "$2"
cd "$2"
# recover.gp expects a sibling of the work directory.
ln -s "$here/proposal.gp" .
mkdir "$mode"
cd "$mode"
run_gp() {
    local script=$1 log=$2
    "$gp" -q -D parisizemax=6G -D threadsizemax=1G -D nbthreads=4 \
        "$here/$script.gp" </dev/null > "$log" 2>&1 || { tail -15 "$log"; exit 1; }
    if grep -E 'at top-level:|skipping file|^FAILED:' "$log"; then exit 1; fi
}
if [[ "$mode" == benchmark ]]; then
    run_gp degree514 setup.log
    mv primal.bin input.bin
else
    cp "$base/primal.bin" input.bin
    cmp "$base/primal.bin" input.bin
    for file in BC.gp dual_basis.bin geom.bin x01_modp.gp fAB.gp; do
        ln -s "$base/$file" .
    done
    sha256sum input.bin dual_basis.bin geom.bin fAB.gp BC.gp x01_modp.gp > inputs.sha256
fi
run_gp relative_basis relative.log
grep -v 'Warning:' relative.log
grep -q '^Completed at ' relative.log
sha256sum primal.bin > basis.sha256
run_gp relative_traces traces.log
grep -q '^All 512 lifts' traces.log
grep -v 'Warning:' traces.log
if [[ "$mode" == benchmark ]]; then
    run_gp recover recover.log
    python3 -B "$here/relative_benchmark.py" > benchmark.log
    cat benchmark.log
    run_gp check check.log
    grep '^CERTIFIED 257 ' check.log
else
    run_gp export export.log
    cp choices.gp column.gp
    python3 -B "$here/rank.py" | tee rank.log
    sha256sum -c inputs.sha256
fi
