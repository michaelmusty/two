#!/bin/bash
# On Chatelet run "order NEW" and then "pairs NEW N FRESH", N = 6 through 12.
# Use "map NEW CHANGE.gp COLUMN FRESH" to get the relative equation and map.
# No copy of the private inputs is required. See portable.md.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
data="$here/../results/height"
cert="$data/portable"
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
run_gp() {
    local name=$1 last=$2 src=${3:-$here/$1.gp}
    "$gp" -q -D recover=0 -D parisizemax=10G -D nbthreads=2 -D threadsizemax=768M \
        "$src" </dev/null > "$name.log" 2>&1 ||
        { tail -15 "$name.log"; return 1; }
    if grep -E 'at top-level:|skipping file|^FAILED:' "$name.log"; then return 1; fi
    grep -q "^$last" "$name.log" || { tail -15 "$name.log"; return 1; }
    grep -E '^[A-Z]' "$name.log" | grep -v 'Warning:'
}
case $1 in
order)
    [[ $# -eq 2 ]]
    mkdir "$2"
    cd "$2"
    x="$data/center60/pass9/centered.json"
    y="$data/projected/pass6/centered.json"
    python3 -B "$here/disc_mod64.py" "$x"
    sage -python -B "$here/portable.py" equations "$x" "$y"
    gzip -dc "$cert/basis.gp.gz" > basis.gp
    cp "$cert/theta.txt" theta.txt
    run_gp portable_order 'Portable actions verified'
    sha256sum portable.bin polynomials.gp > verified.sha256
    echo "Verified the full ring of integers"
    ;;
pairs)
    [[ $# -eq 4 && $3 =~ ^([6-9]|1[0-2])$ ]]
    base=$(cd "$2" && pwd)
    (cd "$base"; sha256sum -c verified.sha256)
    export PROJECTED_PASSES=$3
    mkdir "$4"
    cd "$4"
    ln -s "$base"/{portable.bin,polynomials.gp} .
    ln -s "$here/projected_append.gp" .
    gzip -dc "$cert/initial.gp.gz" > initial.gp
    for i in $(seq "$PROJECTED_PASSES"); do
        gzip -dc "$data/projected/pass$i/change.gp.gz" > "pass$i.gp"
    done
    run_gp portable_list 'Checked two generators'
    # Reuse the original tests without changing the hashed six-pass scripts.
    # Work in the tenth-pass basis and use x as generator, with no denominator.
    cat "$here/portable_integral.gp" > integr.gp
    sed -n '/^check(Q~\*base/,$p' "$here/pair_integral.gp" >> integr.gp
    printf 'read("polynomials.gp");A=xU;B=xV;\n' > fAB.gp
    sed '/^s=2\^31/cs=1;' "$here/pair_places.gp" > propose.gp
    # Scale both sides of the eigenvector equation to separate the discs.
    sed '/^s=2\^31/cs=1; M=M<<16; D=D<<16;' "$here/pair_bounds.gp" > verify.gp
    run_gp integr 'All pairs verified' integr.gp > integrality.log &
    tests=$!
    run_gp propose 'Proposed embeddings at 320' propose.gp
    run_gp verify 'Embedding enclosures verified' verify.gp
    run_gp projected_minimum 'Pair minimum certified up to sign'
    run_gp portable_export 'Wrote 512 columns'
    cp "pass$PROJECTED_PASSES.gp" rows.txt.U.gp
    sage -python -B "$here/portable.py" checkpoint "$cert/ordering.json" rows.txt.U.gp
    sha256sum -c "$cert/pass$PROJECTED_PASSES.sha256"
    wait "$tests" || { tail -12 integr.log; exit 1; }
    cat integrality.log
    echo "Verified the pair minimum and reconstructed the checkpoint"
    ;;
map)
    [[ $# -eq 5 && $4 =~ ^[1-9][0-9]{0,2}$ && $4 -le 512 ]]
    base=$(cd "$2" && pwd)
    (cd "$base"; sha256sum -c verified.sha256)
    mkdir "$5"
    case "$3" in
        *.gz) gzip -dc "$3" > "$5/change.gp" ;;
        *) cp "$3" "$5/change.gp" ;;
    esac
    cd "$5"
    ln -s "$base/portable.bin" .
    gzip -dc "$cert/initial.gp.gz" > initial.gp
    printf 'RJ=%d;\n' "$4" > choice.gp
    run_gp portable_map 'Recovered the integral equation and map'
    ;;
*) echo "Expected order, pairs or map" >&2; exit 1 ;;
esac
