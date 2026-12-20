#!/bin/sh
# Review check 3, driver.  usage: r03_run_chunk.sh SCRATCH K
# Residues of D and J at every prime p = +-1 mod 8 in (2^63 - (K+1)*600000, 2^63 - K*600000), K = 0..63.
# SCRATCH must contain fAB.gp (from r02_export.py).  Output: SCRATCH/res/chunk_KK.txt, read by r07_crt.py.
# The review used:  seq 0 63 | xargs -P 7 -n 1 ./r03_run_chunk.sh SCRATCH
W=$1; K=$2
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$W" && mkdir -p res
OUT=$(printf "res/chunk_%02d.txt" $K)
[ -f "$OUT.done" ] && exit 0
echo "inp=\"fAB.gp\"; hi=2^63-1-$K*600000; lo=hi-599999; out=\"$OUT\"; read(\"$HERE/r03_worker.gp\")" | gp -q -s 512M > "$OUT.log" 2>&1 && touch "$OUT.done"
