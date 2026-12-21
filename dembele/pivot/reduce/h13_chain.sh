#!/bin/sh
# Chatelet: when the reduction of the odd part has written its result, run the 2-part, the primal step,
# the exact polynomial and the verification, one after the other; each step stops the chain if a check fails.
# Same as h12_chain.sh, but with the patched build (d09_patch_gc.py) and the result of h15_run_from400.gp.
# Usage (in two_remote_magma/reduce_poly): sh h13_chain.sh   (logs h06.log ... h09.log)
GP="sw/pari-gc-inst/bin/gp -q"
export GPRC=gprc_gc
while [ ! -s lll_final_sg.bin ]; do sleep 30; done
sleep 60
rm -f odd_basis.bin; cp lll_final_sg.bin odd_basis.bin; echo "chain: using lll_final_sg.bin"
echo "chain: odd part available $(date -u +%H:%M:%S)"
$GP h06_two_part.gp < /dev/null > h06.log 2>&1 || { echo "chain: h06 failed"; exit 1; }
echo "chain: h06 done $(date -u +%H:%M:%S)"
$GP h07_primal.gp < /dev/null > h07.log 2>&1 || { echo "chain: h07 failed"; exit 1; }
echo "chain: h07 done $(date -u +%H:%M:%S)"
$GP h08_exact.gp < /dev/null > h08.log 2>&1 || { echo "chain: h08 failed"; exit 1; }
echo "chain: h08 done $(date -u +%H:%M:%S)"
$GP h09_verify.gp < /dev/null > h09.log 2>&1 || { echo "chain: h09 failed"; exit 1; }
echo "chain: h09 done $(date -u +%H:%M:%S)"
