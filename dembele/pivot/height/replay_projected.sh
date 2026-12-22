#!/bin/bash
# Run on Chatelet. Each mode creates a new directory. See projected.md.
set -euo pipefail
[[ $# -ge 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
data="$here/../results/height/projected"
winner="$data/pass6"
gp=${GP:-gp}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE

run_gp() {
    local name=$1 last=$2 src=${3:-$here/$1.gp}
    "$gp" -q -D recover=0 -D parisizemax=12G -D threadsizemax=1G -D nbthreads=3 \
        "$src" </dev/null > "$name.log" 2>&1 ||
        { tail -15 "$name.log"; exit 1; }
    if grep -E 'at top-level:|skipping file|^FAILED:' "$name.log"; then exit 1; fi
    grep -q "^$last" "$name.log" || { tail -15 "$name.log"; exit 1; }
    grep -vE '^[[:space:]]*\*\*\*' "$name.log"
}

case $1 in
equations|interim)
    [[ $# -eq 2 ]]
    if [[ $1 == interim ]]; then winner="$data/pass3"; fi
    mkdir "$2"
    work=$(cd "$2" && pwd)
    cp "$winner"/{reduced_poly.gp,centers1.txt,centers2.txt} "$work/"
    (cd "$here/../review" && sage -python -B r02_export.py "$work")
    cd "$work"
    sage -python -B "$here/../reduce/h11_verify_gmp.py" . > h11.log
    grep -Fx "F(Psi, g') mod g = 0: True" h11.log
    if [[ $1 == interim ]]; then
        sage -python -B "$here/affine_reduced.py" . -2 2 0 --export . > affine.log
        sage -python -B "$here/projected_tradeoff.py" . > balanced.log
        extra=(balanced.log balanced.json)
    else
        sage -python -B "$here/affine_reduced.py" . -5 3 1 --export . > affine.log
        sage -python -B "$here/projected_budget.py" . > budget.log
        extra=(budget.log budget.json total.json)
    fi
    for f in affine.log centered.json height.json "${extra[@]}"; do
        cmp "$winner/$f" "$f"
    done
    echo "Field map, root disks and equations verified"
    ;;
pairs)
    [[ $# -eq 3 ]]
    expected=$(awk '$2=="exact-inputs.tar.gz" {print $1}' "$here/../results/height/relative514/backup.sha256")
    [[ -n "$expected" && $(sha256sum < "$2" | cut -d' ' -f1) == "$expected" ]]
    mkdir "$3"
    tar -xzf "$2" -C "$3"
    cd "$3"
    sha256sum -c SHA256SUMS
    export GPRC="$PWD/gprc" PROJECTED_PASSES=6
    ln -s "$here/pair_inputs.gp" baseline.gp
    ln -s "$here/projected_append.gp" .
    echo 'read("baseline.gp");read("projected_append.gp");' > pair_inputs.gp
    for i in {1..6}; do
        gzip -dc "$data/pass$i/change.gp.gz" > "pass$i.gp"
    done
    run_gp pair_integral 'All pairs verified' > integrality.log &
    integrality=$!
    run_gp pair_action 'Certified action saved'
    run_gp pair_places 'Proposed embeddings at 320'
    run_gp pair_bounds 'Embedding enclosures verified'
    wait "$integrality" || { tail -15 pair_integral.log; exit 1; }
    cat integrality.log
    run_gp projected_minimum 'Pair minimum certified up to sign'
    ln -s "$winner/reduced_poly.gp" .
    run_gp projected_match 'Equation and class agree'
    # Require that the matched equation is the minimum just established.
    w=$(awk '/^Certified list size / {print $NF}' projected_minimum.log)
    [[ -n "$w" && "$w" == "$(awk '/^Equation column / {gsub(/,/, "", $3); print $3}' projected_match.log)" ]]
    echo "Verified the minimum over the enlarged set of pairs"
    ;;
recover)
    [[ $# -eq 3 ]]
    base=$(cd "$2" && pwd)
    grep -q '^Certified action saved' "$base/pair_action.log"
    mkdir "$3"
    cd "$3"
    export GPRC="$base/gprc"
    ln -s "$base"/{action.bin,coordinates.gp,fAB.gp} .
    gzip -dc "$winner/change.gp.gz" > change.gp
    echo 'RJ = 1;' >selection.gp
    # Keep the original embedding checks and their published hashes unchanged.
    sed 's/default(realprecision,310);/default(realprecision,1300);/;s/l=2304; b=768; out=320;/l=5120; b=3456; out=2816;/' \
        "$here/pair_places.gp" > more.gp
    sed '/^errcol=rowerr/,$d' "$here/pair_bounds.gp" > check.gp
    cat >> check.gp <<'END'
print("row error exponent ",exponent(rowerr)+1);
check(rowerr<2^-2520 && delta<2^-2600,"extra precision");
print("High precision checked");
quit
END
    run_gp more 'Proposed embeddings at 2816' more.gp
    run_gp check 'High precision checked' check.gp
    run_gp projected_select 'Saved centered column'
    sage -python -B "$here/projected_recover.py" "$winner/reduced_poly.gp"
    ;;
*) echo "Expected equations, interim, pairs or recover" >&2; exit 1 ;;
esac
