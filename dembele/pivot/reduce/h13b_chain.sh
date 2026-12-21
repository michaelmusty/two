#!/bin/sh
# Chatelet: continuation of h13_chain.sh once the primal step has written primal.bin = [T, Xr]: the table of sizes,
# the exact polynomial, and the two verifications (PARI; Python/GMP at the same time).  Each step stops the chain if
# it fails; a failure is recorded in chain.rc (nothing is written there when all steps pass).
# Usage (in two_remote_magma/reduce_poly): sh h13b_chain.sh   (logs h07b.log, h08.log, h09.log, h11.log)
GP="sw/pari-gc-inst/bin/gp -q"
export GPRC=gprc_gc
fail() { echo "chain: $1 failed $(date -u +%H:%M:%S)"; echo 1 > chain.rc; exit 1; }
$GP h07b_table.gp < /dev/null > h07b.log 2>&1 || fail h07b
echo "chain: h07b done $(date -u +%H:%M:%S)"
$GP h08_exact.gp < /dev/null > h08.log 2>&1 || fail h08
echo "chain: h08 done $(date -u +%H:%M:%S)"
( sage -python -B h11_verify_gmp.py . > h11.log 2>&1; echo $? > h11.rc ) &
$GP h09_verify.gp < /dev/null > h09.log 2>&1 || fail h09
echo "chain: h09 done $(date -u +%H:%M:%S)"
wait
[ "$(cat h11.rc)" = 0 ] || fail h11
echo "chain: h11 done $(date -u +%H:%M:%S)"
