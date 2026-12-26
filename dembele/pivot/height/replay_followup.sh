#!/bin/bash
# Replay passes 7 and 8, or give the pass-12 pairs directory to replay 12.
set -euo pipefail
[[ $# -eq 2 || $# -eq 3 ]]
here=$(cd "$(dirname "$0")" && pwd)
data="$here/../results/height/projected"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
order=$(cd "$1" && pwd)
mkdir "$2"
work=$(cd "$2" && pwd)
check_one() {
    local pass=$1 col=$2 result=$3 dir="$work/pass$1" reference
    shift 3
    bash "$here/replay_portable.sh" map "$order" "$data/pass$pass/change.gp.gz" "$col" "$dir"
    (
        cd "$dir"
        if [[ $pass == 12 ]]; then
            cmp reduced_poly.gp "$result/reduced_poly.gp"
            "${GP:-gp}" -fq -s 512M -D recover=0 -D nbthreads=1 -D parisizemax=4G \
                >winner.log 2>&1 <<'GP'
read("reduced_poly.gp");
[A,H,G,P,E,tr]=read(Str(getenv("PAIRS12"),"/action.bin"));
if(RJ!=6 || #P!=7576 || P[,7070]!=TenthPassCoordinates~ || tr[,7070]!=[107,118]~,quit(1));
print("Checked pass 12 column 6 against class 7070");
quit
GP
            grep -Fx 'Checked pass 12 column 6 against class 7070' winner.log
        else
            # Older files use a different basis for the coordinate row.
            cmp <(grep -E '^(RJ|gU|gV|psiU|psiV) =' reduced_poly.gp) \
                <(grep -E '^(RJ|gU|gV|psiU|psiV) =' "$result/reduced_poly.gp")
        fi
        mv reduced_poly.gp portable.gp
        echo "Pass $pass column $col equation and map agree"
        cp "$result"/{reduced_poly.gp,centers1.txt,centers2.txt} .
        sage -python -B "$here/affine_reduced.py" . "$@" --export . > affine.log
        for f in affine.log centered.json height.json; do cmp "$result/$f" "$f"; done
        if [[ $pass == 8 || $pass == 12 ]]; then
            reference=pass6
            if [[ $pass == 12 ]]; then reference=pass8; fi
            sage -python -B "$here/projected_budget.py" . --reference "$reference" > budget.log
            for f in budget.log budget.json total.json; do cmp "$result/$f" "$f"; done
        fi
        echo "Pass $pass root checks, optimizations and JSON files reproduced"
    )
}
if [[ $# == 3 ]]; then
    PAIRS12=$(cd "$3" && pwd)
    export PAIRS12
    check_one 12 6 "$data/pass12" 7 14 0
else
    check_one 7 4 "$data/pass7/col4" 23 5 2
    check_one 8 1 "$data/pass8" 33 5 2
fi
