#!/usr/bin/env bash
# Replay the checks from the saved D186, D187 and alternate Weil values.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")/.."
src=$PWD
out="$src/results/height/functions17"
work=$(mktemp -d "${TMPDIR:-/tmp}/functions17.XXXXXXXX")
printf 'Replaying in %s\n' "$work"
sha256sum -c "$out/inputs.sha256"
sage -python -B height/roots17.py "$work/roots.json" | tee "$work/roots.log"
cmp "$out/roots.json" "$work/roots.json"
cmp "$out/roots.log" "$work/roots.log"
sage -python -B height/signs_y.py | tee "$work/signs_y.log"
cmp "$out/signs_y.log" "$work/signs_y.log"
sage -python -B height/bases17.py "$work/bases.json" | tee "$work/bases.log"
cmp "$out/bases.json" "$work/bases.json"
cmp "$out/bases.log" "$work/bases.log"
sage -python -B height/products17.py "$work/products.json" | tee "$work/products.log"
cmp "$out/products.json" "$work/products.json"
cmp "$out/products.log" "$work/products.log"
python3 -B height/mixed_y.py > "$work/mixed_y.m"
if [[ -n "${YMODEL:-}" ]]; then
    (
        cd "$YMODEL"
        sha256sum -c "$out/ymodel.sha256"
        magma -b "$work/mixed_y.m" > "$work/mixed_y.full"
        grep -E '^(MIXED|DONE)\|' "$work/mixed_y.full" > "$work/mixed_y.log"
        cmp "$out/mixed_y.log" "$work/mixed_y.log"
    )
    printf 'One-orbit determinant check on Y passed.\n'
else
    printf 'Set YMODEL to the D186 prec_5 archive to also run the mixed determinant test.\n'
fi
python3 -B height/bases17.py B > "$work/B.m"
python3 -B height/bases17.py C > "$work/C.m"

# Supply only the model for the degree-four part of script 37.
# The cover data in cx_in.m are used only from degree seven on.
mkdir "$work/probe_model"
cd "$work/probe_model"
cp "$src/results/C_model_good_at_odd_primes.m" exact_lists.m
printf '%s\n' 'cx_A:=[]; cx_P:=[]; cx_exps4:=[]; cx_exps7:=[]; cx_j:=0;' > cx_in.m
DMAX=4 OUT=ring4.m magma -b "$src/37_integral_ring.m" > ring.log
grep 'DONE|37_INTEGRAL_RING' ring.log
magma -b "$src/height/base_jets.m" | tee jets.log
cmp "$out/jets.log" jets.log
# Compare the input to the third evaluation under the recorded Magma build.
printf '%s  cubicsB.m\n' '395fe589e11927337a2a9164165af4ec7774147d38fad81d8d1eb304ef7820c2' | sha256sum -c -
cd "$work"
cp "$src/exact_lists.m" "$src/padic_lib.m" .
mkdir results
cp "$src/results/c16_N1.m" "$src/results/c16_N2.m" results/
printf 'All degree-17 and sign checks passed. Magma inputs retained in %s\n' "$work"
