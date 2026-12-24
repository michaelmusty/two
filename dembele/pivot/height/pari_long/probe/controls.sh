#!/bin/bash
set -euo pipefail
umask 077
ulimit -c 0
ulimit -v 1572864
d=$PWD/build/Olinux-x86_64
work=$(mktemp -d controls.XXXXXX)
echo "$work"
unset PARI8_SAVE PARI8_MODE
for mode in stock reference compact; do
    cmd=("$GP")
    if [[ $mode != stock ]]; then
        cmd=(env "LD_LIBRARY_PATH=$d" "PARI8_MODE=$mode" "$d/gp-dyn")
    fi
    timeout -k 5 120 nice -n 15 "${cmd[@]}" -fq -s 32M -D parisizemax=512M \
        -D nbthreads=1 -D recover=0 src/controls.gp \
        </dev/null >"$work/$mode.out" 2>"$work/$mode.log"
    [[ $(grep -c '^CHECK ' "$work/$mode.out") == 24 ]]
    cmp "$work/stock.out" "$work/$mode.out"
    if [[ $mode != stock ]]; then
        [[ $(grep -c '^STACK returned-from-LLL ' "$work/$mode.log") -ge 24 ]]
    fi
    echo "$mode 24 exact checks"
done
sha256sum "$work"/*.out
