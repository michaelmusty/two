#!/bin/sh
# Chatelet: the stronger reduction of the basis of the maximal order, after h07 (primal.bin exists): export, block
# reduction by windows with block sizes 20, 30 and 40, import (bkz/primal.bin), then in the directory bkz the table,
# the exact polynomial and the two verifications for the new element.  Each step stops this chain if it fails.
# Usage (in two_remote_magma/reduce_poly): sh h14_chain.sh
#   (logs h14a.log, h14_20.log, h14_30.log, h14_40.log, h14b.log, bkz/h07b.log, bkz/h08.log, bkz/h09.log, bkz/h11.log)
GP="$PWD/sw/pari-gc-inst/bin/gp -q"
export GPRC="$PWD/gprc_gc"
fail() { echo "bkz: $1 failed $(date -u +%H:%M:%S)"; exit 1; }
[ -s primal.bin ] || fail "no primal.bin:"
echo "bkz: start $(date -u +%H:%M:%S)"
$GP h14a_export.gp < /dev/null > h14a.log 2>&1 || fail export
sage -python -B h14_bkz_windows.py primal_rows.txt 20 100 45 260 6 > h14_20.log 2>&1 || fail "block size 20"
echo "bkz: block size 20 done $(date -u +%H:%M:%S)"
sage -python -B h14_bkz_windows.py primal_rows.txt 30 100 15 260 6 > h14_30.log 2>&1 || fail "block size 30"
echo "bkz: block size 30 done $(date -u +%H:%M:%S)"
sage -python -B h14_bkz_windows.py primal_rows.txt 40 120 8 260 6 > h14_40.log 2>&1 || fail "block size 40"
echo "bkz: block size 40 done $(date -u +%H:%M:%S)"
$GP h14b_import.gp < /dev/null > h14b.log 2>&1 || fail import
cd bkz || exit 1
for f in BC.gp fAB.gp geom.bin dual_basis.bin x01_modp.gp; do ln -sf ../$f $f; done
$GP ../h07b_table.gp < /dev/null > h07b.log 2>&1 || fail h07b
$GP ../h08_exact.gp < /dev/null > h08.log 2>&1 || fail h08
echo "bkz: h08 done $(date -u +%H:%M:%S)"
( sage -python -B ../h11_verify_gmp.py . > h11.log 2>&1; echo $? > h11.rc ) &
$GP ../h09_verify.gp < /dev/null > h09.log 2>&1 || fail h09
echo "bkz: h09 done $(date -u +%H:%M:%S)"
wait
[ "$(cat h11.rc)" = 0 ] || fail h11
echo "bkz: h11 done $(date -u +%H:%M:%S)"
