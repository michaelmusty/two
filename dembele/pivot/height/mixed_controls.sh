#!/bin/bash
# Artificial inputs stress-test saturation and the full recognition path.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
prep=$(cd "$1" && pwd)
control=$(cd "$2" && pwd)
gp=${GP:-gp}
export GPRC="$here/gprc" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir "$3"
cd "$3"
ln -s "$prep"/{portable.bin,prime.gp,tests.bin} "$here/mixed_free.gp" .
ln -s "$prep/embeddings/places.bin" .
ln -s "$control/moments.gp" observed.gp
cat > fixtures.gp <<'GP'
default(recover,0);
[A,B,J,H,E,F,th]=read("portable.bin");
[D,Icols,C,R]=read("tests.bin");
read("prime.gp"); read("observed.gp");
q=673^precN;
x=A*E[,1]; y=B*E[,1];
u=th+8*x; v=th-32*x+16*y;
write("columns.gp",[[1,th],[1,u],[1,v]]);
den=scaleAA+1;
if(gcd(den,q)!=1,quit(1));
write("moments.gp","read(\"observed.gp\");full=1;scaleAC=1;scaleCC=1;");
write("moments.gp","momAC=",lift(Mod(D*u,q)/den)~,";momCC=",lift(Mod(D*v,q)/den)~,";");
quit
GP
run_gp() {
    "$gp" -q -s 256M -D recover=0 -D nbthreads=1 "$1" </dev/null
}
run_gp fixtures.gp
run_gp "$here/mixed_span.gp" > span.log 2>&1
grep -Fxq 'Verified saturated minima' span.log
mv columns.gp artificial.gp
run_gp "$here/mixed_recover.gp" > test.log 2>&1
grep -Fxq 'Completed coordinate tests' test.log
cat > verify.gp <<'GP'
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
read("observed.gp");
[aa,ac,cc]=read("columns.gp");
[t,u,v]=read("artificial.gp");
check(ac==[scaleAA+1,u[2]] && cc==[scaleAA+1,v[2]],"free denominators");
print("Recovered both altered columns with a denominator outside the predictions");
mins=readvec("minima.gp");
check(#mins==5 && mins[5][1]==[1,2,3],"full span");
check(denominator(mins[5][2])==16,"denominator of minimizer");
w=mins[5][4]~;
check(w==B*E[,1] || w==-B*E[,1],"known pass-six generator");
print("Recovered the pass-six generator up to sign with coefficient denominator 16");
quit
GP
run_gp verify.gp
