#!/bin/bash
# Check reuse of the roots for both reductions and rejection of the wrong input.
set -euo pipefail
umask 077
ulimit -c 0
ulimit -v 1572864
d=$PWD/build/Olinux-x86_64
work=$(mktemp -d roots.XXXXXX)
echo "$work"
cd "$work"
export LD_LIBRARY_PATH="$d" PARI8_MODE=compact
unset PARI8_SAVE PARI8_RESTORE PARI8_CHECKPOINT
gp=("$d/gp-dyn" -fq -D recover=0 -D nbthreads=1 -D parisizemax=512M)
PARI8_CHECKPOINT=1 "${gp[@]}" >save.out 2>save.log <<'GP'
h=x^4-8; b=nfbasis(h); print(polredbest([h,b],1))
quit
GP
grep -q '^ROOTS saved at 128 bits' save.log
test -s roots.bin
export PARI8_RESTORE="$PWD/roots.bin"
"${gp[@]}" >load.out 2>load.log <<'GP'
h=x^4-8; b=nfbasis(h); a=polredbest([h,b],1);
if(a!=polredabs([h,b],1) || subst(h,'x,a[2])!=0,error("map failed"));print(a)
quit
GP
cmp load.out save.out
[[ $(grep -c '^ROOTS restored at 128 bits' load.log) == 2 ]]
"${gp[@]}" >reject.out 2>reject.log <<'GP'
h=x^4-2; b=nfbasis(h);
iferr(polredbest([h,b]),E,if(errname(E)=="e_MISC" && component(E,1)=="wrong roots checkpoint",print("REJECTED")))
quit
GP
grep -qx REJECTED reject.out
echo 'Both maps agree and the wrong input was rejected'
