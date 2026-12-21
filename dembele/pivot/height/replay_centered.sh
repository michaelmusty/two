#!/bin/bash
# Replay the archimedean checks and all changes of variables on Chatelet.
# Pass two optional paths (results directory and the original BKZ-60 GP
# file) to run from an isolated directory outside a full checkout.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
results=${1:-"$here/../results/height/center60"}
base=${2:-"$here/../reduce/results/bkz60/reduced_poly.gp"}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
work=$(mktemp -d "$PWD/replay-center.XXXXXX")
trap 'rm -rf -- "$work"' EXIT

check_family() {
    local name=$1 source=$2 target=$3
    shift 3
    mkdir "$work/$name"
    cp "$source" "$work/$name/reduced_poly.gp"
    cp "$results/$name"/centers{1,2}.txt "$work/$name/"
    sage -python -B "$here/affine_reduced.py" "$work/$name" "$@" \
        --export "$work/$name" > "$work/$name/affine.log"
    diff -u "$results/$name/affine.log" "$work/$name/affine.log"
    cmp "$results/$name/$target.json" "$work/$name/$target.json"
    echo "Reproduced $name/$target.json and the affine minima"
}

check_family col1 "$base" budget 9 4 0 --budget
check_family col5 "$results/col5/reduced_poly.gp" height 33 -3 -1
check_family pass9 "$results/pass9/reduced_poly.gp" centered -3 17 -1
sage -python -B "$here/linear_span.py" "$work/col1" "$work/col5" "$work/pass9" > "$work/span.log"
diff -u "$results/span.log" "$work/span.log"
echo "Reproduced the mixed trace, integrality and T2 checks"
python3 -B "$here/disc_mod64.py" "$work/pass9/centered.json" > "$work/disc_mod64.log"
diff -u "$results/pass9/disc_mod64.log" "$work/disc_mod64.log"
echo "Reproduced the discriminant exponent at 2 using coefficients modulo 64"
