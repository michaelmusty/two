\\ Exact characteristic polynomial over K = Q(pi) of the chosen short element alpha of the maximal order, and the
\\ polynomial Psi with Psi(alpha) = theta * g'(alpha).  alpha is the J-th vector of the reduced primal basis: its
\\ l-coordinates are 4*Jb*Y2^-T*T[,J] (exact rationals, never formed).  Everything is computed modulo 62-bit primes
\\ p = +-1 mod 8, for both square roots of 2, and combined by the Chinese remainder theorem; the last CHK primes are
\\ only used to check that the result does not change.  Also compared with the numerical values from the embeddings
\\ (relative agreement to 256 bits; the proof in h09 does not use any of this).
\\ Writes reduced_poly.gp:  RJ, RT (the vector T[,J]), gU, gV (g = sum (gU[i+1] + gV[i+1]*pi) X^i), psiU, psiV.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h08_exact.gp < /dev/null      (index J from h08_choice.gp, "RJ = ...;", if present)
default(realprecision, 600);
read("BC.gp"); read("fAB.gp"); RJ = 0; iferr(read("h08_choice.gp"), E, RJ = 0);
n = 257; N = 2*n; idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
s = 2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
read("x01_modp.gp");
G = read("geom.bin"); reps = [G[3], G[4]];
D = read("dual_basis.bin"); Y2 = D[1]; Yt = Y2~;
Pm = read("primal.bin"); T = Pm[1]; Xr = Pm[2];
\\ default choice: the element outside K with the smallest numerical characteristic polynomial (table of h07_primal.gp)
if(RJ == 0, RJ = vecsort(select(t -> !t[3], Pm[3]), (a, b) -> sign(a[4] - b[4]))[1][1]);
print("element chosen: number ", RJ, " of the reduced primal basis");
tJ = T[,RJ]; v = Xr[,RJ];
t0 = getwalltime();
\\ numerical g and Psi from the embeddings
\\ for the embedding e: the conjugates c_k of alpha (one of each complex pair) and theta_k = s*(root of P);
\\   P = prod (x - c_k),  Q = sum_k theta_k prod_{j != k} (x - c_j)      (then g = P and Psi = Q at this embedding),
\\ accumulated factor by factor (no division); Pa, Qa are the same with |c_k|, |theta_k| and all signs positive:
\\ they bound the rounding errors of P and Q coefficient by coefficient.
npol(e) = { my(row = if(e == 1, 0, n), P = 1, Q = 0, Pa = 1, Qa = 0, c, th, L, M, La, Ma);
  for(k = 1, #reps[e], th = s*reps[e][k];
    if(imag(reps[e][k]) == 0,
      row++; c = v[row]; L = 'x - c; M = real(th); La = 'x + abs(c); Ma = abs(th),
      c = (v[row+1] + I*v[row+2]) / sqrt(2); row += 2;
      L = 'x^2 - 2*real(c)*'x + norm(c); M = 2*real(th)*'x - 2*real(th*conj(c)); La = ('x + abs(c))^2; Ma = 2*abs(th)*('x + abs(c)));
    Q = Q*L + P*M; P = P*L; Qa = Qa*La + Pa*Ma; Pa = Pa*La);
  [P, Q, Pa, Qa]; }
{ my(N1 = npol(1), N2 = npol(2));
  ngU = Vecrev((N1[1] + N2[1])/2, n+1); ngV = Vecrev((N1[1] - N2[1])/(2*sqrt(2)), n+1);
  npU = Vecrev((N1[2] + N2[2])/2, n); npV = Vecrev((N1[2] - N2[2])/(2*sqrt(2)), n);
  bdg = Vecrev(N1[3] + N2[3], n+1); bdp = Vecrev(N1[4] + N2[4], n); }
\\ The coefficients have several thousand bits, more than the precision: real numbers are never rounded here.
bits(v) = vecmax(apply(x -> #binary(x), v));                                    \\ exact integers
bitsr(v) = vecmax(apply(x -> if(x == 0, 0, max(exponent(x) + 1, 0)), v));       \\ real numbers
print("numerical: g coefficients up to ", max(bitsr(ngU), bitsr(ngV)), " bits (bound ", bitsr(bdg), "); Psi coefficients up to ", max(bitsr(npU), bitsr(npV)), " bits (bound ", bitsr(bdp), "); ", (getwalltime()-t0)\1000, " s");
\\ number of primes from the bounds (not from the numerical values); the primes exceed 2^62
CHK = 4; NP = (max(bitsr(bdg), bitsr(bdp)) + 80) \ 61 + 1 + CHK;
\\ modular images
onep(p) = { my(r = lift(sqrt(Mod(2, p))), u = matsolve(Mod(Yt, p), Mod(tJ, p)), c0 = 4*u[n+1..N], c1 = 4*u[1..n], res = vector(2), ir2 = 1/Mod(2, p), ir = 1/Mod(2*r, p), gU, gV, pU, pV);
  for(e = 1, 2, my(rr = if(e == 1, r, p - r), S = modp_setup(p, rr), a = modp_elt(S, c0 + rr*c1)); res[e] = modp_gpsi(S, a));
  gU = vector(n+1, k, (polcoef(res[1][1], k-1) + polcoef(res[2][1], k-1)) * ir2); gV = vector(n+1, k, (polcoef(res[1][1], k-1) - polcoef(res[2][1], k-1)) * ir);
  pU = vector(n, k, (polcoef(res[1][2], k-1) + polcoef(res[2][2], k-1)) * ir2); pV = vector(n, k, (polcoef(res[1][2], k-1) - polcoef(res[2][2], k-1)) * ir);
  [gU, gV, pU, pV]; }
PR = List(); RES = List(); { my(p = 2^62); while(#PR < NP, p = nextprime(p + 1); if(p % 8 == 1 || p % 8 == 7, listput(PR, p); listput(RES, onep(p));
    if(#PR % 5 == 0, print("   ", #PR, " of ", NP, " primes, ", (getwalltime()-t0)\1000, " s")))); }
crt(comp, len, np) = vector(len, k, centerlift(chinese(vector(np, i, RES[i][comp][k]))));
gU = crt(1, n+1, NP); gV = crt(2, n+1, NP); psiU = crt(3, n, NP); psiV = crt(4, n, NP);
okst = gU == crt(1, n+1, NP-CHK) && gV == crt(2, n+1, NP-CHK) && psiU == crt(3, n, NP-CHK) && psiV == crt(4, n, NP-CHK);
\\ Comparison with the numerical values.  The embeddings are known to about 1000 bits (600 digits, less the
\\ cancellation in the dual basis) and the coefficients have several thousand bits, so the comparison is relative to
\\ the bounds bdg, bdp above (sums of absolute values of the terms): required |exact - numerical| < 2^-256 * bound.
relerr(ex, nu, bd) = vecmax(vector(#ex, k, abs(ex[k] - nu[k]) / bd[k]));
rdg = max(relerr(gU, ngU, bdg), relerr(gV, ngV, bdg)); rdp = max(relerr(psiU, npU, bdp), relerr(psiV, npV, bdp));
okg = rdg < 2.^(-256); okp = rdp < 2.^(-256);
print("stable when the last ", CHK, " primes are dropped: ", okst);
print("agreement with the numerical values (error below 2^-256 of the bound): g ", okg, ", Psi ", okp, "; log2 of the largest ratios: ", if(rdg == 0, "-oo", precision(log(rdg)/log(2), 9)), ", ", if(rdp == 0, "-oo", precision(log(rdp)/log(2), 9)));
print("g monic: ", gU[n+1] == 1 && gV[n+1] == 0, "; coefficients of g up to ", max(bits(gU), bits(gV)), " bits (f: ", max(bits(A), bits(B)), " bits); of Psi up to ", max(bits(psiU), bits(psiV)), " bits");
write("reduced_poly.gp", "RJ = ", RJ, ";\nRT = ", tJ~, ";\ngU = ", gU, ";\ngV = ", gV, ";\npsiU = ", psiU, ";\npsiV = ", psiV, ";");
print("done, ", (getwalltime()-t0)\1000, " s");
if(!(okst && okg && okp), print("A CHECK FAILED"); quit(1));
quit
