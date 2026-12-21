\\ The 2-part.  Input: odd_basis.bin (reduced basis of the odd-part lattice L, as GT = Rt*Y; a copy of the
\\ lll_final*.bin of whichever run of h05 finished first), dyadic_lattice.bin (A2).
\\ The dual of the maximal order is  (1/4) * L2,   L2 = { y' in L : (2^12 A2) y' = 0 mod 2^14 }      (index 2^4613 in L).
\\ Reduces L2 and writes dual_basis.bin = [Y2, GT2] (Y2 = exact integer basis of L2, GT2 = Rt*Y2).
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h06_two_part.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924; E2 = 14;
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
read("h04_staged.gp");
wbin(F, x) = { system(Str("rm -f ", F)); writebin(F, x); }      \\ writebin appends to an existing file
detcheck(M, v2) = { my(p = nextprime(2^62 + random(2^40)), dd = lift(matdet(Mod(M, p)) / Mod(KN * 2^v2, p))); dd == 1 || dd == p - 1; }
t0 = getwalltime();
GT = read("odd_basis.bin");
Y = matrix(N, N); for(j = 1, N, Y[,j] = backsub(Rt, GT[,j]));
print("odd part: basis recovered exactly; all columns satisfy the congruence: ", ((g * Y) % KN) == vector(N), "; |det| = KN (mod a prime): ", detcheck(Y, 0), "; ", (getwalltime()-t0)\1000, " s");
D = read("dyadic_lattice.bin"); A2l = D[1];
print("A2: min valuation ", D[2], ", min absolute precision ", D[3]);
if(D[2] < -12 || D[3] < E2 + 2, error("unexpected valuations in A2"));
A2i = matrix(N, N, i, j, lift(Mod(A2l[i,j] * 2^12, 2^E2)));
Mm = (A2i * Y) % 2^E2;
K2 = matkermod(Mm, 2^E2);
U = mathnfmodid(K2, 2^E2);
v2 = sum(i = 1, N, valuation(U[i,i], 2));
print("2-adic conditions: kernel with ", #K2, " generators; index of the sublattice 2^", v2, " (expected 2^4613); diagonal exponents: ", vecsort(vector(N, i, valuation(U[i,i], 2)), , 8));
if(((Mm * U) % 2^E2) != matrix(N, N), error("the sublattice does not satisfy the 2-adic conditions"));
if(n == 257 && v2 != 4613, print("A CHECK FAILED: index of the 2-part"); quit(1));
G2 = GT * U;
t1 = getwalltime();
GT2 = qflll(G2, 3);
wbin("dual_gt2.bin", GT2);
print("reduction: ", (getwalltime()-t1)\1000, " s");
Y2 = matrix(N, N); for(j = 1, N, Y2[,j] = backsub(Rt, GT2[,j]));
ck = [((g * Y2) % KN) == vector(N), ((A2i * Y2) % 2^E2) == matrix(N, N), detcheck(Y2, v2), (Y2[n+1,] % 4) == vector(N), (Y2[1,] % 4) == vector(N)];
print("checks on the reduced basis: odd congruence ", ck[1], "; 2-adic conditions ", ck[2], "; |det| = KN*2^", v2, " (mod a prime): ", ck[3]);
print("pairing with 1 and pi integral (rows n+1 and 1 divisible by 4): ", ck[4], " ", ck[5]);
if(ck != [1, 1, 1, 1, 1], print("A CHECK FAILED"); quit(1));
ln = vector(N, j, sqrtint(norml2(GT2[,j])));
print("log2 T2-length of the reduced basis of the dual of the maximal order (after dividing by 4): min ", #binary(vecmin(ln)) - 1 - PSC - 2, ", max ", #binary(vecmax(ln)) - 1 - PSC - 2);
wbin("dual_basis.bin", [Y2, GT2]);
print("done, ", (getwalltime()-t0)\1000, " s");
quit
