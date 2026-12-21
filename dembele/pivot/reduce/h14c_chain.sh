#!/bin/sh
# Chatelet: continuation of h14_chain.sh from its checkpoint with larger blocks (50, then 60), import into the
# directory bkz60, and there the table, the exact polynomial and the two verifications.
# Usage (in two_remote_magma/reduce_poly, after the block reduction of h14_chain.sh has ended): sh h14c_chain.sh
#   (logs h14_50.log, h14_60.log, h14b60.log, bkz60/h07b.log, bkz60/h08.log, bkz60/h09.log, bkz60/h11.log)
GP="$PWD/sw/pari-gc-inst/bin/gp -q"
export GPRC="$PWD/gprc_gc"
export BKZDIR=bkz60
fail() { echo "bkz60: $1 failed $(date -u +%H:%M:%S)"; exit 1; }
echo "bkz60: start $(date -u +%H:%M:%S)"
sage -python -B h14_bkz_windows.py primal_rows.txt 50 100 ${SW50:-10} 260 8 > h14_50.log 2>&1 || fail "block size 50"
echo "bkz60: block size 50 done $(date -u +%H:%M:%S)"
sage -python -B h14_bkz_windows.py primal_rows.txt 60 120 ${SW60:-6} 260 8 > h14_60.log 2>&1 || fail "block size 60"
echo "bkz60: block size 60 done $(date -u +%H:%M:%S)"
$GP h14b_import.gp < /dev/null > h14b60.log 2>&1 || fail import
cd bkz60 || exit 1
for f in BC.gp fAB.gp geom.bin dual_basis.bin x01_modp.gp; do ln -sf ../$f $f; done
$GP ../h07b_table.gp < /dev/null > h07b.log 2>&1 || fail h07b
$GP ../h08_exact.gp < /dev/null > h08.log 2>&1 || fail h08
echo "bkz60: h08 done $(date -u +%H:%M:%S)"
( sage -python -B ../h11_verify_gmp.py . > h11.log 2>&1; echo $? > h11.rc ) &
$GP ../h09_verify.gp < /dev/null > h09.log 2>&1 || fail h09
echo "bkz60: h09 done $(date -u +%H:%M:%S)"
wait
[ "$(cat h11.rc)" = 0 ] || fail h11
echo "bkz60: h11 done $(date -u +%H:%M:%S)"
