\\ Test of the 2-adic part of h06_two_part.gp at full size before the final reduction has finished.
\\ The index of the sublattice cut out by the 2-adic conditions does not depend on the basis of the odd-part lattice L,
\\ so an unreduced basis of L in dimension 514 is enough: the reduced basis of dimension 400 (sg_400.bin) extended by
\\ the 114 new vectors exactly as in stage() of h04_staged.gp.  Expected: index 2^4613.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q d13_twopart_pretest.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924; E2 = 14;
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
read("h04_staged.gp");
t0 = getwalltime();
GT = read("sg_400.bin");
{ my(m = #GT, m2 = N, k = m2 - m, z, KZ, A, P, W, QB, Q, iK);
  z = matsolve(GT, vectorv(m, i, i == 1));
  KZ = (KN * Rt[1,1]) * z; if(denominator(KZ) != 1, error("KN * Y^-1 e_1 is not integral"));
  QB = vecmax(apply(x -> #binary(x), concat(Vec(abs(GT))))) + #binary(m) + 3; Q = 2^QB; iK = lift(1/Mod(KN, Q));
  A = matrix(m, k, i, j, (centerlift(Mod(-g[m+j] * KZ[i], KN)) * iK) % Q);
  P = (GT * A) % Q; W = matrix(m, k, i, j, centerlift(Mod(P[i,j], Q)));
  Gm = matconcat([GT, W + Rt[1..m, m+1..m2]; matrix(k, m), Rt[m+1..m2, m+1..m2]]); }
print("unreduced basis of L in dimension ", #Gm, ": ", (getwalltime()-t0)\1000, " s");
Y = matrix(N, N); for(j = 1, N, Y[,j] = backsub(Rt, Gm[,j]));
print("basis recovered exactly; all columns satisfy the congruence: ", ((g * Y) % KN) == vector(N), "; ", (getwalltime()-t0)\1000, " s");
D = read("dyadic_lattice.bin"); A2l = D[1];
print("A2: min valuation ", D[2], ", min absolute precision ", D[3]);
A2i = matrix(N, N, i, j, lift(Mod(A2l[i,j] * 2^12, 2^E2)));
Mm = (A2i * Y) % 2^E2;
K2 = matkermod(Mm, 2^E2);
U = mathnfmodid(K2, 2^E2);
v2 = sum(i = 1, N, valuation(U[i,i], 2));
ex = vector(N, i, valuation(U[i,i], 2));
print("2-adic conditions: kernel with ", #K2, " generators; index of the sublattice 2^", v2, " (expected 2^4613); diagonal exponents: ", vecsort(ex, , 8), "; ", (getwalltime()-t0)\1000, " s");
print("number of diagonal entries with each exponent 0..14: ", vector(15, e, #select(x -> x == e - 1, ex)));
print("positions of the first and last diagonal entry different from 1: ", vecmin(select(i -> ex[i] > 0, [1..N])), " ", vecmax(select(i -> ex[i] > 0, [1..N])));
print("the sublattice satisfies the conditions: ", ((Mm * U) % 2^E2) == matrix(N, N));
print("largest entry of U: ", vecmax(concat(Vec(U))), "; done, ", (getwalltime()-t0)\1000, " s");
quit
