#!/bin/sh
# Review check 5c: re-run one packet of the D196 verification with a local build of the released worker.
# usage: r08_packet.sh WORKER_BINARY OUTDIR I     (packet I = primes 64*I+1 .. 64*I+64 of primes.txt, I = 0..814)
# A packet passes when the worker exits with status 0 and prints exactly its 64 primes.
# Build (assertions must stay enabled, so no -DNDEBUG):
#   cc -O3 -std=c11 -I$SAGE_LOCAL/include -L$SAGE_LOCAL/lib -Wl,-rpath,$SAGE_LOCAL/lib ../theta/cubic196.c -lflint -lgmp -o verify196
# The review used:  seq 0 814 | xargs -P 6 -n 1 ./r08_packet.sh WORKER OUTDIR
BIN=$1; OUT=$2; I=$3
HERE=$(cd "$(dirname "$0")" && pwd)
D=$HERE/../results/theta_d196
F=$(printf "%s/%04d" "$OUT" $I)
[ -f "$F.ok" ] && exit 0
LO=$((64*I+1)); HI=$((64*I+64))
sed -n "${LO},${HI}p" "$D/primes.txt" > "$F.exp"
"$BIN" $(cat "$F.exp") < "$D/cache/input.bin" > "$F.out" 2> "$F.err"
RC=$?
if [ $RC -eq 0 ] && cmp -s "$F.exp" "$F.out" && [ $(wc -l < "$F.out") -eq 64 ]; then touch "$F.ok"; rm -f "$F.exp" "$F.err"; else echo "$I rc=$RC" >> "$OUT/FAILED"; fi
