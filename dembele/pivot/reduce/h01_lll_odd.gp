\\ Lattice reduction for the odd part.  Lattice: y in Z^514 = (y0_1..y0_257, y1_1..y1_257) with
\\   sum_i KW_i*(y0_i + KR*y1_i) = 0 mod KN      (knap1.gp),
\\ i.e. the elements xi = sum_i (y0_i + y1_i*pi) l_i^* of the dual of Lambda + Z[pi]*theta^2 (odd part only).
\\ Geometry: the T2 form, through the triangular factor R of geom.bin, scaled by 2^PSC and rounded.
\\ Writes lll1_input.bin = [M, Rt] before the reduction and lll1.bin = reduced basis M*T afterwards.
\\ Usage: GPRC=gprc_lll gp -q h01_lll_odd.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924;
if(KJ != 1, error("pivot is not the first coordinate"));
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
print("scaled R: diagonal bits min ", vecmin(vector(N, i, #binary(abs(Rt[i,i])))), ", max ", vecmax(vector(N, i, #binary(abs(Rt[i,i])))));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
M = Rt; big = KN*Rt[1,1];
M[1,1] = big; for(j = 2, N, M[1,j] = centerlift(Mod(Rt[1,j] - g[j]*Rt[1,1], big)));
writebin("lll1_input.bin", [M, Rt]);
print("input written; first row has ", #binary(big), " bits; starting the reduction");
t0 = getwalltime();
MT = qflll(M, 3);
writebin("lll1.bin", MT);
nr = vector(N, j, sqrt(norml2(MT[,j])*1.) / 2.^PSC);
print("reduction finished in ", (getwalltime()-t0)\1000, " s; T2 lengths of the reduced dual basis: log2 min ", precision(log(vecmin(nr))/log(2), 9), ", max ", precision(log(vecmax(nr))/log(2), 9), " (average expected about -8.3)");
quit
