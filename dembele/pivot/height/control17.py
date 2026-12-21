"""Compare the D186 line-function basis with PARI's degree-17 result."""
import json
import os
from pathlib import Path
import subprocess

RESULTS = Path(__file__).resolve().parent.parent / "results"


def gp_data():
    matrices = json.loads((RESULTS / "harbater_moments_d186.json").read_text())
    root = json.loads((RESULTS / "harbater_witness_d186.json").read_text())

    # The GP input below consists only of integers and integer arrays.
    def emit(x):
        if type(x) is int:
            return str(x)
        if type(x) is list:
            return "[" + ",".join(emit(y) for y in x) + "]"
        raise ValueError("unexpected data type")

    return emit([root["base_low_to_high"], root["numerator_low_to_high"],
                 root["denominator"], matrices["coefficients_low_to_high"],
                 matrices["matrices"], matrices["columns"]])


CHECK = r"""
default(recover,0);
default(realprecision,100);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=17;
[base,num,den,eqn,forms,cols]=DATA;
H=Polrev(base); w=Mod(Polrev(num)/den,H); f=Polrev(eqn);
check(cols==vector(n,j,j-1) && poldegree(f)==n && poldegree(H)==n,"D186 data");
check(polisirreducible(H) && minpoly(w)==f,"D186 witness");
[Q,a]=polredabs(H,1);
check(Q==H && subst(H,'x,a)==0,"Elkies equation");
print("PARI returns the Elkies polynomial, largest coefficient ",vecmax(abs(Vec(Q))));
\\ Certify the T2 interval by disjoint disks and linear dominance.
upper(z)=abs(real(z))+abs(imag(z));
lower(z)=max(abs(real(z)),abs(imag(z)));
{
 my(r=2^-64,q=2^128,t=0,roots=polroots(Q),err);
 my(c=apply(z->(round(real(z)*q)+I*round(imag(z)*q))/q,roots));
 for(i=1,n,
   my(A=subst(Q,'x,'x+c[i]));
   for(j=1,i-1,check(lower(c[i]-c[j])>2*r,"disjoint disks"));
   check(lower(polcoef(A,1))*r>upper(polcoef(A,0))+sum(j=2,n,upper(polcoef(A,j))*r^j),"one root");
   check(upper(c[i])<129,"size");
   t+=real(c[i])^2+imag(c[i])^2
 );
 err=n*(2*129*r+r^2);
 check(341517807/10^7<t-err && t+err<341517808/10^7,"T2 enclosure");
 print("T2 of the Elkies root lies between 34.1517807 and 34.1517808")
}
B=Mat(vector(n,i,forms[1][i]~)); C=Mat(vector(n,i,forms[2][i]~));
check(B==B~ && C==C~ && matsize(B)==[n,n],"symmetric forms");
M=B^(-1)*C;
check(charpoly(M)==f,"multiplication");
\\ In the D186 basis the first vector is 1, the second is w.
J=matconcat(vector(n,j,(M^(j-1))[,1]));
W=matconcat(vector(n,j,Vecrev(lift(w^(j-1)),n)~));
S=W*J^(-1);
check(S*J==W && S[,1]==matid(n)[,1] && S[,2]==Vecrev(lift(w),n)~,"field map");
T=matrix(n,n,i,j,trace(Mod('x^(i+j-2),H)));
check(S~*T*S==B && B*M==C,"trace pairings");
e=matid(n)[,2]; v=S^(-1)*e;
check(S*v==e,"canonical root in line coordinates");
check(sum(i=1,n,v[i]!=0)==17 && exponent(denominator(v))+1==5474,"line coordinates");
print("Nonzero coordinates of the Elkies root ",sum(i=1,n,v[i]!=0)," of ",n);
print("Bits of the common denominator ",exponent(denominator(v))+1);
\\ If t = a/b with a,b in the span of the first k columns,
\\ the columns of [S_k,t*S_k] satisfy a rational relation.
L=matconcat(vector(n,j,Vecrev(lift(Mod('x^j,H)),n)~));
dims=apply(k->2*k-matrank(concat(S[,1..k],(L*S)[,1..k])),[2,6,8,9,17]);
check(dims==[0,0,0,1,17],"ratio spaces");
print("Intersection dimensions for k = 2,6,8,9,17 ",dims);
\\ Remove the content modulo Z, then center the trace.
nf=nfinit(H);
check(nf.zk[1]==1,"integral basis begins with 1");
{
 my(low,idx);
 for(j=2,n,
    my(c=nfalgtobasis(nf,Mod(Polrev(S[,j]),H)),y,b);
    c[1]=0;
    c/=content(c);
    check(denominator(c)==1,"primitive coordinates");
    y=nfbasistoalg(nf,c);
    y-=round(trace(y)/n);
    b=abs(trace(y^2));
    if(j==2 || b<low,low=b;idx=j-1)
 );
 print("Least absolute second trace after primitive scaling and centering ",low," at column ",idx);
 check(low>10^82,"comparison to the Elkies root")
}
print("All degree-17 comparisons passed");
quit
"""


if __name__ == "__main__":
    result = subprocess.run([os.environ.get("GP", "gp"), "-q", "-D", "parisizemax=2G"],
                            input=CHECK.replace("DATA", gp_data()), text=True,
                            capture_output=True)
    print(result.stdout, end="")
    if (result.returncode or "All degree-17 comparisons passed" not in result.stdout
            or "at top-level" in result.stderr or "skipping file" in result.stderr):
        raise SystemExit(result.stderr or "GP comparison failed")
