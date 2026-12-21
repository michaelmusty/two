#!/bin/bash
# Chatelet. Use the checked output directory of replay_pairs.sh.
# bash replay_triples.sh PAIR_DIRECTORY NEW_DIRECTORY
set -euo pipefail
[[ $# -eq 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
input=$(cd "$1" && pwd)
gp=${GP:-gp}
cc=${CC:-cc}
mkdir "$2"
cd "$2"
for f in action.bin coordinates.gp dual_basis.bin outside.bin prefix-gram.bin gprc; do
    test -s "$input/$f"
    ln -s "$input/$f" .
done
data="$here/../results/height/relative514/triples"
(cd "$data" && sha256sum -c rows.sha256)
ln -s "$data/rows.gp" .
export GPRC="$PWD/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -c 0
run_gp() {
    local name=$1
    "$gp" -q -D parisizemax=8G -D threadsizemax=1G -D nbthreads=4 \
        "$here/$name.gp" </dev/null > "$name.log" 2>&1 ||
        { tail -15 "$name.log"; exit 1; }
    if grep -E 'at top-level:|skipping file|^FAILED:' "$name.log"; then exit 1; fi
    grep -q '^Wrote' "$name.log"
    grep -E '^(Verified|Dependent|Wrote)' "$name.log"
}
"$cc" -std=c11 -O3 -Wall -Wextra -Werror "$here/triple_minimum.c" -o triple_minimum
"$cc" -std=c11 -O3 -Wall -Wextra -Werror -fopenmp "$here/triple_integral.c" -lgmp -o triple_integral
run_gp triple_gram
run_gp triple_forms
./triple_minimum < tri-gram.txt
OMP_NUM_THREADS=${TRACE_THREADS:-16} ./triple_integral < tri-forms.txt
echo 'All triple checks passed'
