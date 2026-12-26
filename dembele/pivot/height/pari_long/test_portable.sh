#!/bin/bash
# Optional, bounded diagnostic for the specific dyadic order from basis_cost.gp.
# Use a fresh scratch directory and the monitored copy of PARI 2.17.4.
set -euo pipefail
umask 077
ulimit -c 0
ulimit -v 10485760
build=$(realpath "$1")
d="$build/Olinux-x86_64"
test -s field-input.bin
test ! -e portable-test.log
test ! -e field-change.bin
(cd "$build/.." && sha256sum -c --quiet build.sha256)
cc -O2 -Wall -fPIC -shared -I"$d" -I"$build/src/headers" -o field-call.so -xc - <<'C'
#include "pari.h"
GEN field_call(GEN y)
{
  if (typ(y)!=t_MAT || lg(y)!=515 || nbrows(y)!=514) pari_err_DIM("pass eight");
  return ZM_lll(y,0.99,LLL_KEEP_FIRST);
}
C
export LD_LIBRARY_PATH="$d" PARI8_PROGRESS=1 PARI8_QR=2 MALLOC_ARENA_MAX=2
unset PARI8_QR_CHECK
timeout -k 10 420 nice -n 18 "$d/gp-dyn" -fq -s 256M -D recover=0 \
    -D nbthreads=1 -D parisizemax=7G >portable-test.log 2>&1 <<'GP'
install("field_call","G","fieldcall","./field-call.so");
[Y,p,C,err,E,F]=read("field-input.bin");
check(b,s)=if(!b,print("FAILED ",s);quit(1));
check(p==320 && err<2^-52 && C[,1..2]==E && denominator(Y)==1 && matsize(Y)==[514,514],"order input");
print("PARI ",version()," portable order, scale 2^",p);
t0=getwalltime();
T=fieldcall(Y);
print("Returned after ",getwalltime()-t0," ms");
check(matsize(T)==[514,514] && denominator(T)==1 && T[,1]==matid(514)[,1] && abs(matdet(T))==1,"change of basis");
print("Verified a unimodular change fixing 1");
writebin("field-change.bin",T);
quit
GP
test -s field-change.bin
grep -qx 'Verified a unimodular change fixing 1' portable-test.log
