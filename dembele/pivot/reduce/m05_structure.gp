\\ Structure of the quotient O_max / Lambda at odd primes, from the exact data of m04_exact.gp.
\\ Lambda = Z[pi]-span of l = (1, theta/4, (s/4)^2 h_b); dB = det of its trace form; W_k = adj(B) C e_k, so that
\\ (theta/4) * l_k has l-coordinates W_k / dB.  Writes knap1.gp (modulus and weights of the congruence defining the dual lattice).
\\ Usage: GPRC=gprc_big gp -q m05_structure.gp < /dev/null
read("exact_adj.gp");
n = 257; bl(x) = if(x == 0, 0, #binary(abs(x)));
N = dB[1]^2 - 2*dB[2]^2; v2 = valuation(N, 2); No = abs(N) >> v2;
print("N(det B): ", bl(N), " bits, sign ", sign(N), ", 2-adic valuation ", v2, " (so v_pi(det B) = ", v2, "); odd part ", bl(No), " bits");
sq = 0; print("odd part of N(det B) is a perfect square: ", issquare(No, &sq)); if(sq, print("   square root: ", bl(sq), " bits"));
\\ the ideal (dB) as a Z-lattice in Z^2 (x + y*pi <-> (x,y)): Hermite basis (a,0), (b,c)
addv(L, z) = { my(a = L[1], b = L[2], c = L[3], x = z[1], y = z[2], g, u, v, a2, b2);
  if(c == 0 && y == 0, return([gcd(a, x), 0, 0]));
  [u, v, g] = gcdext(c, y); b2 = u*b + v*x; a2 = gcd(a, (y*b - c*x)/g); if(a2, b2 = b2 % a2); [a2, b2, g]; }
ideal(gens) = { my(L = [0, 0, 0]); for(i = 1, #gens, my(z = gens[i]); L = addv(L, z); L = addv(L, [2*z[2], z[1]])); L; }
Id = ideal([dB]); print("ideal (det B): index ", bl(Id[1]*Id[3]), " bits, c = ", if(bl(Id[3]) < 40, Id[3], Str(bl(Id[3]), " bits")));
c2 = Id[3] >> valuation(Id[3], 2); if(c2 != 1, print("   odd part of c is not 1: ", bl(c2), " bits (quotient not cyclic as an abelian group)"));
r = (-Id[2] * (1/Mod(Id[3], No))); r = lift(r); print("pi -> r mod N_odd, r^2 = 2: ", (r^2 - 2) % No == 0);
\\ weights for each of the three elements
G = vector(#COLS); om = vector(#COLS);
{ for(k = 1, #COLS,
  om[k] = vector(n, i, (W[k][i][1] + r*W[k][i][2]) % No);
  G[k] = No; for(i = 1, n, G[k] = gcd(G[k], om[k][i]));
  print("element (theta/4)*l_", COLS[k]-1, ": denominator modulus N_odd/G has ", bl(No/G[k]), " bits; equals sqrt(N_odd): ", sq && (No/G[k] == sq));
); }
Gall = gcd(G); print("all three together: modulus ", bl(No/Gall), " bits");
\\ are the conditions of elements 2, 3 implied by element 1?  (weights proportional modulo the modulus of element 1)
{ my(m1 = No/G[1], w1 = om[1]/G[1], j0 = 0, inv);
  for(i = 1, n, if(gcd(w1[i], m1) == 1, j0 = i; break));
  print("first coordinate with weight invertible modulo the modulus: ", j0);
  if(j0, inv = 1/Mod(w1[j0], m1);
    for(k = 2, #COLS, my(wk = om[k], lam = Mod(wk[j0], m1)*inv, ok = 1);
      for(i = 1, n, if(Mod(wk[i], m1) != lam*w1[i], ok = 0; break));
      print("   element ", COLS[k]-1, " proportional to element 1 modulo that modulus: ", ok)));
  \\ small prime factors of the modulus
  my(m = m1, fa = List());
  forprime(p = 3, 2*10^6, my(e = valuation(m, p)); if(e, listput(fa, [p, e]); m /= p^e));
  print("small prime factors of the modulus (p < 2*10^6): ", Vec(fa), "; cofactor ", bl(m), " bits, probable prime: ", if(bl(m) < 3000, ispseudoprime(m), "not tested"));
  write("knap1.gp", "KN=", m1, ";\nKR=", r % m1, ";\nKW=", vector(n, i, w1[i] % m1), ";\nKJ=", j0, ";\nV2=", v2, ";");
}
quit
