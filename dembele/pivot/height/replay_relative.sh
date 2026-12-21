#!/bin/bash
# Run on Chatelet in a fresh work directory using the saved proof inputs.
# bash replay_relative.sh exact-inputs.tar.gz WORKDIR
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
gp=${GP:-gp}
test "$#" -eq 2
expected=$(awk '$2=="exact-inputs.tar.gz" {print $1}' "$here/../results/height/relative514/backup.sha256")
test -n "$expected" && test "$(sha256sum < "$1" | cut -d' ' -f1)" = "$expected" || exit 1
mkdir "$2"
tar -xzf "$1" -C "$2"
cd "$2"
sha256sum -c SHA256SUMS
unset RELATIVE_OTHER RELATIVE_SAVE
export GPRC="$PWD/gprc" RELATIVE_ORDER="$PWD"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir regenerated
out="$PWD/regenerated"
(cd "$here/../review" && sage -python -B r02_export.py "$out")
cmp regenerated/fAB.gp fAB.gp
sage -python -B "$here/../reduce/t01_dyadic_basis.py" "$PWD"
echo "Rebuilt the D193 factor and the local valuation basis"
python3 -B "$here/relative_pencil.py" | tee pencil.log
for name in odd dyadic order moments; do
    if [[ -f "relative_$name.gp" ]]; then
        cmp "$here/relative_$name.gp" "relative_$name.gp"
    fi
    "$gp" -q -D parisizemax=6G -D threadsizemax=1G -D nbthreads=4 \
        "$here/relative_$name.gp" </dev/null > "$name.log" 2>&1 || { tail -15 "$name.log"; exit 1; }
    grep -E '^(B integral|C integral|All 257|Odd|Dyadic|Expected|Verified|Exact|Distinct|Total|Newton|Least|GCD|Excluded)' "$name.log"
done
grep -q '^C integral on the enlarged module' odd.log
grep -q '^Verified the full local module at 2' dyadic.log
grep -q '^Exact H06 index verified' order.log
grep -q '^Excluded all integral generators' moments.log
echo "Exact replay passed"
