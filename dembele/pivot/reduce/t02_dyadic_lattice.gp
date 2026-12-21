\\ The maximal order at pi = sqrt(2), in coordinates on the basis l = (1, theta/4, (s/4)^2 h_b) of Lambda, 2-adically.
\\ Real coordinates: an element sum_i (c0_i + c1_i*pi) l_i is the vector (c0; c1) in Q_2^514.
\\   F  = matrix of multiplication by theta = 4 B^-1 C (2-adic solve),   x_k = F^k e_1 = coordinates of theta^k,
\\   beta_0 = h(theta)/pi^80,  beta_(m+1) = (theta - r) b_m(theta) / pi^floor(v_m + 5/16)      (dyadic_basis.gp)
\\ M2 = coordinates of the beta_j and of pi*beta_j.  Checks: v_2(det M2) = -3585; 1 and theta integral; stable under theta.
\\ Writes dyadic_lattice.bin = [A2, vmin] with A2 = M2^T * Jb: a vector y = (y0; y1) of dual coordinates is in the dual of
\\ the maximal order at 2 iff A2*y is 2-integral.
\\ Usage: gp -q -D parisizemax=30G t02_dyadic_lattice.gp < /dev/null    (reads BC.gp, dyadic_basis.gp)
read("BC.gp"); read("dyadic_basis.gp");
n = 257; N = 2*n; PR = 4000;
idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
blk(X, Y) = matrix(N, N, i, j, my(a = if(i > n, i - n, i), b = if(j > n, j - n, j)); if((i > n) == (j > n), X[idx(a,b)], if(j > n, 2*Y[idx(a,b)], Y[idx(a,b)])));
pmul(v) = concat(2*v[n+1..N], v[1..n]);             \\ multiplication by pi
divpi(v, e) = if(e % 2 == 0, v / 2^(e/2), pmul(v) / 2^((e+1)/2));
vmin(M) = { my(m = 10^9); for(i = 1, #M, my(c = M[,i]); for(j = 1, #c, if(c[j] != 0, m = min(m, valuation(c[j], 2))))); m; }
t0 = getwalltime();
Bt = blk(Bx, By) + O(2^PR); Ct = blk(Cx, Cy) + O(2^PR);
F = 4*matsolve(Bt, Ct);
print("F = 4 B^-1 C: min valuation of an entry ", vmin(F), ", min absolute precision ", vecmin(apply(x -> padicprec(x, 2), concat(Vec(F)))), "; ", (getwalltime()-t0)\1000, " s");
X = matrix(N, n); { my(x = vectorv(N, i, (i == 1) + O(2^PR))); for(k = 1, n, X[,k] = x; x = F*x); }
print("coordinates of theta: equal to 4*e_2: ", X[,2] == vectorv(N, i, 4*(i == 2)), "; min valuation in the coordinates of theta^k, k <= 256: ", vmin(X));
\\ polynomial arithmetic over Z[pi] modulo 2^DBITS on lists of pairs
MM = 2^DBITS;
zmul(u, v) = [(u[1]*v[1] + 2*u[2]*v[2]) % MM, (u[1]*v[2] + u[2]*v[1]) % MM];
xmr(b) = { my(d = #b, out = vector(d + 1, i, [0, 0])); for(i = 1, d, out[i+1] = (out[i+1] + b[i]) % MM; out[i] = (out[i] - zmul(DR, b[i])) % MM); out; }   \\ (X - r) * b
coords(p) = { my(a = vectorv(n, k, if(k <= #p, p[k][1], 0) + O(2^DBITS)), b = vectorv(n, k, if(k <= #p, p[k][2], 0) + O(2^DBITS))); X*a + pmul(X*b); }
M2 = matrix(N, N);
{ my(c = divpi(coords(DH), 80)); M2[,1] = c; M2[,n+1] = pmul(c);
  for(m = 0, 255, my(e = floor(DV[m+1] + 5/16)); c = divpi(coords(xmr(DB[m+1])), e); M2[,m+2] = c; M2[,n+m+2] = pmul(c)); }
print("M2 built: min valuation ", vmin(M2), ", min absolute precision ", vecmin(apply(x -> padicprec(x, 2), concat(Vec(M2)))), "; ", (getwalltime()-t0)\1000, " s");
dM = matdet(M2); print("2-adic valuation of det M2: ", valuation(dM, 2), " (expected -3585)");
Mi = M2^(-1);
colv(j) = vecmin(apply(x -> if(x == 0, 10^9, valuation(x, 2)), Vec(Mi[,j])));
print("integrality of the basis of Lambda (min valuation of the coordinates on the local integral basis):");
print("   1: ", colv(1), ", pi: ", colv(n+1), ", theta/4: ", colv(2), ", pi*theta/4: ", colv(n+2));
{ my(vb = vector(255, b, min(colv(2+b), colv(n+2+b)))); print("   l_b, b = 0..254: min ", vecmin(vb), ", max ", vecmax(vb), "; number with negative valuation: ", #select(x -> x < 0, vb)); }
print("stability under multiplication by theta: min valuation of M2^-1 F M2 = ", vmin(Mi*F*M2));
\\ dual condition matrix
Jb = matrix(N, N, i, j, (i == j + n) || (j == i + n));
A2 = (M2~) * Jb;
A2l = matrix(N, N, i, j, lift(A2[i,j]));
print("A2: min valuation ", vmin(A2), ", min absolute precision ", vecmin(apply(x -> padicprec(x, 2), concat(Vec(A2)))));
writebin("dyadic_lattice.bin", [A2l, vmin(A2), vecmin(apply(x -> padicprec(x, 2), concat(Vec(A2))))]);
print("done, ", (getwalltime()-t0)\1000, " s");
quit
