#!/bin/bash
# Replay the two comparisons on Chatelet. An optional fourth argument
# selects a fresh timed run with a monitored PARI build.
set -euo pipefail
umask 077
ulimit -c 0
if [[ $# != 3 && $# != 4 ]]; then
    echo "Usage: bash compare_bases.sh ORDER8 PAIRS8 FRESH [BUILD]" >&2
    exit 2
fi
src=$(cd "$(dirname "$0")" && pwd)
data="$src/../../results/height/pari8/conditioning"
order=$(realpath "$1")
pairs=$(realpath "$2")
gp=$(command -v "${GP:-gp}")
build=
if [[ $# == 4 ]]; then build=$(realpath "$4"); fi
mkdir "$3"
work=$(realpath "$3")
unset USE_PASS_EIGHT READ_FIELD_CHANGE
export WRITE_FIELD_INPUT=1
for name in original eight; do
    (
        mkdir "$work/$name"
        cd "$work/$name"
        if [[ $name == eight ]]; then export USE_PASS_EIGHT=1; fi
        ln -s "$order"/{input.gp,basis.bin} .
        ln -s "$pairs"/{initial.gp,pass8.gp,portable.bin,action.bin,places.bin} .
        # Reuse the pair verifier up to the point where it saves its own data.
        grep -q '^writebin("certified.bin"' "$pairs/verify.gp"
        sed '/^writebin("certified.bin"/,$d' "$pairs/verify.gp" >enclosures.gp
        "$gp" -fq -s 256M -D recover=0 -D nbthreads=1 -D parisizemax=4G \
            "$src/basis_cost.gp" </dev/null | tee basis-cost.log
        grep -qx 'Basis comparison complete' basis-cost.log
        test -s field-input.bin
        if [[ -n $build ]]; then
            bash "$src/test_portable.sh" "$build"
            grep -E '^(Returned after|Verified a unimodular)' portable-test.log
        else
            gzip -dc "$data/$name/field-change.gp.gz" >field-change.gp
            export READ_FIELD_CHANGE=1
        fi
        "$gp" -fq -s 128M -D recover=0 -D nbthreads=1 -D parisizemax=2G \
            "$src/test_lengths.gp" </dev/null | tee lengths.log
        grep -qx 'No improvement over pass eight by T2' lengths.log
        if [[ -z $build ]]; then diff -u "$data/$name/lengths.log" lengths.log; fi
    )
done
