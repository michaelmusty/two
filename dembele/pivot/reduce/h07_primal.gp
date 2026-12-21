\\ From the reduced basis of the dual of the maximal order (dual_basis.bin) to short elements of the maximal order.
\\   dual elements   xi_j = sum_i (Y2[i,j]/4) l_i^*        (coordinates (y0; y1), y_i = y0_i + y1_i*pi)
\\   primal basis    x_i  with Tr_{E/Q}(x_i xi_j / (2 pi)) = delta_ij;  l-coordinates: columns of 4*Jb*Y2^-T
\\   embeddings      X = diag(+-2 sqrt2) * (V^T)^-1,  V = AA * Y2 / 4      (rows as in geom.bin)
\\ Checks the embeddings of 1, pi and theta and reduces the primal basis (LLL on the rounded embedding matrix).
\\ Writes primal.bin = [T, Xr]: T unimodular (primal reduced basis = primal basis * T), Xr its embeddings.
\\ h07b_table.gp then adds a third component, the table of the sizes of the characteristic polynomials.
\\ The dual basis of a reduced basis, taken in reverse order, is again nearly reduced (its Gram-Schmidt lengths are the
\\ inverses of the original ones); the primal basis is therefore reversed before the reduction, which then has
\\ little to do.  (In the given order the reduction would start from the worst possible ordering.)
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h07_primal.gp < /dev/null
default(realprecision, 600);
G = read("geom.bin"); AA = G[1]; reps = [G[3], G[4]];
D = read("dual_basis.bin"); Y2 = D[1];
n = 257; N = 2*n; s = 2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
t0 = getwalltime();
V = (AA * Y2) / 4;
dl = vector(N, j, log(norml2(V[,j]))/log(4));
print("dual basis: log2 T2-length min ", precision(vecmin(dl), 9), ", max ", precision(vecmax(dl), 9), ", mean ", precision(vecsum(dl)/N, 9), "; ", (getwalltime()-t0)\1000, " s");
Dg = vector(N, i, if(i <= n, 1, -1) * 2*sqrt(2));
X = matdiagonal(Dg) * (V~)^(-1);
pl = vector(N, j, log(norml2(X[,j]))/log(4));
print("primal basis (dual of the reduced dual basis): log2 T2-length min ", precision(vecmin(pl), 9), ", max ", precision(vecmax(pl), 9), ", mean ", precision(vecsum(pl)/N, 9), "; ", (getwalltime()-t0)\1000, " s");
cov = log(abs(matdet(X)))/log(2);
print("log2 of the covolume of the primal lattice: ", precision(cov, 19), "   (maximal order of the real field: 2913/2 = 1456.5)");
if(n == 257 && abs(cov - 2913/2) > 1e-50, print("A CHECK FAILED: covolume"); quit(1));
\\ embedding vectors of known elements: value v at a real root -> v;  at a complex root -> sqrt2*Re, sqrt2*Im
embvec(fn) = { my(L = List()); for(e = 1, 2, my(sg = if(e == 1, 1, -1)); for(k = 1, #reps[e], my(v = fn(reps[e][k], sg));
    if(imag(reps[e][k]) == 0, listput(L, real(v)), listput(L, sqrt(2)*real(v)); listput(L, sqrt(2)*imag(v))))); Vec(L)~; }
{ my(u1 = Y2[n+1,]~ / 4, up = Y2[1,]~ / 4, ut = Y2[n+2,]~, e1, ep, et);
  e1 = embvec((z, sg) -> 1); ep = embvec((z, sg) -> sg*sqrt(2)); et = embvec((z, sg) -> s*z);
  my(er = [vecmax(abs(X*u1 - e1)), vecmax(abs(X*up - ep)), vecmax(abs(X*ut - et)) / vecmax(abs(et))]);
  print("1, pi and theta from the primal basis: coefficients integral ", denominator(u1) == 1, " ", denominator(up) == 1,
        "; max errors of the embeddings ", precision(er[1], 9), " ", precision(er[2], 9), " ", precision(er[3], 9), " (relative)");
  if(denominator(u1) != 1 || denominator(up) != 1 || vecmax(er) > 1e-100, print("A CHECK FAILED: embeddings of 1, pi, theta"); quit(1)); }
\\ reduce the primal basis
Xi = matrix(N, N, i, j, round(X[i, N+1-j] << 300));          \\ columns in reverse order
t1 = getwalltime();
T1 = qflll(Xi);
T = matrix(N, N, i, j, T1[N+1-i, j]);                         \\ reduced basis = X * T
{ my(p = nextprime(2^62), d = lift(matdet(Mod(T, p))), ok = (d == 1 || d == p - 1) && matsize(T) == [N, N]);
  print("primal reduction: ", (getwalltime()-t1)\1000, " s; det T = +-1 (mod a prime): ", ok);
  if(!ok, print("A CHECK FAILED: T"); quit(1)); }
Xr = X * T;
rl = vector(N, j, log(norml2(Xr[,j]))/log(4));
print("reduced primal basis: log2 T2-length min ", precision(vecmin(rl), 9), ", max ", precision(vecmax(rl), 9), ", mean ", precision(vecsum(rl)/N, 9), "  (the element 1 has ", precision(log(N)/log(4), 9), ")");
system("rm -f primal.bin.tmp"); writebin("primal.bin.tmp", [T, Xr]); system("mv -f primal.bin.tmp primal.bin");      \\ complete or absent
print("done, ", (getwalltime()-t0)\1000, " s");
quit
