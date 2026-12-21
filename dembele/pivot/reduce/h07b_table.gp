\\ Table of the numerical characteristic polynomials over K of the elements of the reduced basis of the maximal order.
\\ Reads primal.bin = [T, Xr] (h07_primal.gp, or h14b_import.gp in the directory bkz) and geom.bin, and writes
\\ primal.bin = [T, Xr, table],  table[j] = [j, log2 T2-length, in K?, bits of the largest coefficient, distance to Z].
\\ The coefficients have several thousand bits and the embeddings are known to 600 digits, so the coefficients
\\ cannot be rounded here: only their sizes are used (h08 chooses the element with the table and computes exactly).
\\ The distance to Z is computed for coefficients below 1000 bits only (-1 otherwise); it is a check for small examples.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h07b_table.gp < /dev/null
default(realprecision, 600);
G = read("geom.bin"); reps = [G[3], G[4]];
Pm = read("primal.bin"); T = Pm[1]; Xr = Pm[2]; N = #Xr; n = N \ 2;
t0 = getwalltime();
rl = vector(N, j, log(norml2(Xr[,j]))/log(4));
\\ for the embedding e the n conjugates are read off the embedding vector (one of each complex pair)
conj_of(v, e) = { my(L = List(), row = if(e == 1, 0, n)); for(k = 1, #reps[e], if(imag(reps[e][k]) == 0, row++; listput(L, v[row]),
    listput(L, (v[row+1] + I*v[row+2]) / sqrt(2)); row += 2)); Vec(L); }
cpol(v, e) = { my(c = conj_of(v, e), P = 1); for(k = 1, #c, if(imag(c[k]) == 0, P *= ('x - c[k]), P *= ('x^2 - 2*real(c[k])*'x + norm(c[k])))); P; }
bitsr(v) = vecmax(apply(x -> if(x == 0, 0, max(exponent(x) + 1, 0)), v));      \\ size of real numbers, without rounding
onetab(j) = { my(v = Xr[,j], P1 = cpol(v, 1), P2 = cpol(v, 2), ca = Vec((P1 + P2)/2), cb = Vec((P1 - P2)/(2*sqrt(2))), c1 = conj_of(v, 1), inK, mx, dz = -1);
  inK = vecmax(abs(vector(#c1, k, c1[k] - c1[1]))) < 1e-50;
  mx = max(bitsr(ca), bitsr(cb));
  if(mx < 1000, dz = precision(max(vecmax(abs(ca - round(ca))), vecmax(abs(cb - round(cb)))), 9));
  [j, precision(rl[j], 9), inK, mx, dz]; }
tab = vector(N, j, onetab(j));
system("rm -f primal.bin.tmp"); writebin("primal.bin.tmp", [T, Xr, tab]); system("mv -f primal.bin.tmp primal.bin");
print("elements of K among the reduced basis: ", apply(t -> t[1], select(t -> t[3], tab)));
{ my(dz = apply(t -> t[5], select(t -> !t[3] && t[5] != -1, tab)));
  if(#dz, print("largest distance from Z of a numerically computed coefficient (", #dz, " elements with coefficients below 1000 bits): ", vecmax(dz))); }
srt = vecsort(select(t -> !t[3], tab), (a, b) -> sign(a[4] - b[4]));
print("smallest characteristic polynomials (index, log2 T2-length, largest coefficient in bits):");
for(i = 1, min(12, #srt), print("   ", srt[i][1], "  ", srt[i][2], "  ", srt[i][4]));
print("largest: ", srt[#srt][4], " bits; median ", srt[#srt\2][4], " bits");
print("done, ", (getwalltime()-t0)\1000, " s");
quit
