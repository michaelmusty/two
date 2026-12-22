#!/bin/bash
# Check the two new records from a verified portable order. No private inputs.
set -euo pipefail
[[ $# -eq 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
data="$here/../results/height/projected"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
order=$(cd "$1" && pwd)
mkdir "$2"
work=$(cd "$2" && pwd)
check_one() {
    local pass=$1 col=$2 result=$3 dir="$work/pass$1"
    shift 3
    bash "$here/replay_portable.sh" map "$order" "$data/pass$pass/change.gp.gz" "$col" "$dir"
    (
        cd "$dir"
        # The older file records a different basis for the coordinate row.
        # Check both polynomial components and both numerator components.
        cmp <(grep -E '^(RJ|gU|gV|psiU|psiV) =' reduced_poly.gp) \
            <(grep -E '^(RJ|gU|gV|psiU|psiV) =' "$result/reduced_poly.gp")
        mv reduced_poly.gp portable.gp
        echo "Pass $pass column $col equation and map agree"
        cp "$result"/{reduced_poly.gp,centers1.txt,centers2.txt} .
        sage -python -B "$here/affine_reduced.py" . "$@" --export . > affine.log
        for f in affine.log centered.json height.json; do cmp "$result/$f" "$f"; done
        if [[ "$pass" == 8 ]]; then
            sage -python -B "$here/projected_budget.py" . --reference pass6 > budget.log
            for f in budget.log budget.json total.json; do cmp "$result/$f" "$f"; done
        fi
        echo "Pass $pass root checks, optimizations and JSON files reproduced"
    )
}
check_one 7 4 "$data/pass7/col4" 23 5 2
check_one 8 1 "$data/pass8" 33 5 2
