\\ Timing data for h09_verify.gp and h11_verify_gmp.py at full size: random f, g, Psi of degree 257 with the sizes
\\ expected for the real data (f: 102,736 bits throughout, which is more than the real f; g: roots of size 2^14;
\\ Psi: 3,900 bits).  The identity does not hold for random data, so both scripts must answer "0"/"False" (exit code 1).
\\ Usage: in an empty directory,  gp -q d11_fake_full.gp < /dev/null
n = 257; setrand(7); rho = 2^14;
gU = vector(n+1, i, if(i == n+1, 1, (random(513) - 256) * rho^(n-i+1)));
gV = vector(n+1, i, if(i == n+1, 0, (random(513) - 256) * rho^(n-i+1)));
psiU = vector(n, i, random(2^3900) - 2^3899); psiV = vector(n, i, random(2^3900) - 2^3899);
A = vector(n+1, i, if(i == n+1, 1, random(2^102736) - 2^102735)); B = vector(n+1, i, if(i == n+1, 0, random(2^102736) - 2^102735));
system("rm -f fAB.gp reduced_poly.gp");
write("fAB.gp", "A = ", A, ";\nB = ", B, ";");
write("reduced_poly.gp", "RJ = 0;\nRT = [];\ngU = ", gU, ";\ngV = ", gV, ";\npsiU = ", psiU, ";\npsiV = ", psiV, ";");
print("written");
quit
