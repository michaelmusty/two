#!/bin/bash
# Compare the QR outputs in the private build with unmodified QR_init.
# Input is the 514-column suborder matrix saved by storage.sh.
set -euo pipefail
umask 077
ulimit -c 0
ulimit -v 12582912
d=$PWD/build/Olinux-x86_64
export MATRIX=$(realpath "$1")
test -r "$MATRIX"
out=$(mktemp -d qr.XXXXXX)
echo "$out"
cc -O2 -Wall -fPIC -shared -I"$d" -Ibuild/src/headers -o "$out/test.so" -xc - <<'C'
#include "pari.h"
extern int p8qr(GEN,GEN*,GEN*,GEN*,long);
long tryqr(GEN m, long bits)
{
  pari_sp av = avma;
  GEN b, q, l;
  long ok = p8qr(m, &b, &q, &l, nbits2prec(bits));
  return gc_long(av,ok);
}
C
cd "$out"
export MALLOC_ARENA_MAX=2
export LD_LIBRARY_PATH="$d" PARI8_QR=8 PARI8_PROGRESS=1 PARI8_QR_CHECK=1
timeout -k 5 1200 nice -n 15 "$d/gp-dyn" -fq -s 128M -D recover=0 -D nbthreads=1 \
    -D parisizemax=8G >check.out 2>check.log <<'GP'
install("tryqr","lGL","tryqr","./test.so");
m=read(getenv("MATRIX"));
if(matsize(m)!=[514,514],error("wrong matrix"));
testqr(z,bits,want)={my(start=getwalltime(),ok=tryqr(z,bits));if(ok!=want,error("unexpected status"));print("checked ",#z," columns ",bits," bits, status ",ok," elapsed ms ",getwalltime()-start)};
testqr(matrix(128,128),576,0);
testqr(m[1..64,1..64],32768,1);
testqr(m,1600,1);
testqr(m,5760,1);
quit
GP
cat check.out
[[ $(grep -c ' qr-checked ' check.log) == 4 ]]
grep -E ' qr-(begin|end|checked) ' check.log
export PARI8_QR=7
timeout -k 5 220 nice -n 15 "$d/gp-dyn" -fq -s 128M -D recover=0 -D nbthreads=1 \
    -D parisizemax=4G >extra.out 2>extra.log <<'GP'
install("tryqr","lGL","tryqr","./test.so");
m=read(getenv("MATRIX"));
testqr(z,bits,want)={my(start=getwalltime(),ok=tryqr(z,bits));if(ok!=want,error("unexpected status"));print("checked ",#z," columns ",bits," bits, status ",ok," elapsed ms ",getwalltime()-start)};
testqr(m[1..7,1..7],935040,1);
testqr(m,576,1);
z=m;z[,102]=vector(514,j,0)~;
testqr(z,512,0);
quit
GP
cat extra.out
[[ $(grep -c ' qr-checked ' extra.log) == 3 ]]
grep -E ' qr-(begin|end|checked) ' extra.log
# Check the complete dynamic precision path with exact orthogonal
# columns and a large spread. The reversed lengths trigger FLATTER.
cat >end.gp <<'GP'
h=matrix(128,128,i,j,(-1)^hammingweight(bitand(i-1,j-1))*2^(128-j));
u=qflll(h);
if(abs(matdet(u))!=1 || (h*u)~*(h*u)!=matdiagonal(vector(128,j,128*4^(j-1))),error("bad test transform"));
print(u);
quit
GP
for tag in stock private; do
    cmd="$d/gp-dyn"
    if [[ $tag == stock ]]; then cmd=$GP; fi
    (
        if [[ $tag == stock ]]; then unset LD_LIBRARY_PATH; fi
        timeout -k 5 180 nice -n 15 "$cmd" -fq -s 128M -D recover=0 -D nbthreads=1 \
            -D parisizemax=2G end.gp </dev/null >"$tag.out" 2>"$tag.log"
    )
done
test -s stock.out
cmp stock.out private.out
grep -q ' flat-done n=128 ' private.log
grep -q ' dpe-start n=128 ' private.log
echo "128-column reduction agrees with stock through FLATTER and LLL"
sha256sum stock.out private.out
# Repeat with the settings used in the full run, without a serial check
# inside each call. Time only the QR calls, excluding file I/O.
unset PARI8_QR_CHECK
timeout -k 5 120 nice -n 15 "$d/gp-dyn" -fq -s 128M -D recover=0 -D nbthreads=1 \
    -D parisizemax=3G >timing.out 2>timing.log <<'GP'
install("tryqr","lGL","tryqr","./test.so");
m=read(getenv("MATRIX"));
for(i=1,2,my(bits=[1600,5760][i],t=getwalltime());if(!tryqr(m,bits),error("failed QR"));print(bits," bits, 7 workers, elapsed ms ",getwalltime()-t));
quit
GP
cat timing.out
timeout -k 5 120 nice -n 15 "$d/gp-dyn" -fq -s 128M -D recover=0 -D nbthreads=1 \
    -D parisizemax=2G end.gp </dev/null >seven.out 2>seven.log
cmp stock.out seven.out
sha256sum seven.out
