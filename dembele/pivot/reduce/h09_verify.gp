\\ Proof that K[X]/(g) and K[X]/(f) are isomorphic, K = Q(pi), pi^2 = 2:  with G = g'(X) and F the homogenization of f,
\\      F(Psi, G) = sum_{k=0}^{257} f_k Psi^k G^(257-k) = 0   in  Z[pi][X]/(g),
\\ computed exactly.  Since gcd(g, g') = 1 (checked modulo a prime), G is invertible modulo g, so t = Psi/G is a root
\\ of f in K[X]/(g); the map K[T]/(f) -> K[X]/(g), T -> t, is then an injective homomorphism of K-algebras of the same
\\ dimension 257 (f is irreducible), hence an isomorphism, and g is irreducible.
\\ The sum is evaluated by halving the range of k:
\\      E(a, c) = sum_{a <= k < c} f_k Psi^(k-a) G^(c-1-k) = E(a, b) G^(c-b) + Psi^(b-a) E(b, c),      F(Psi, G) = E(0, 258),
\\ so that the largest numbers (about 10^6 bits) occur in a few products only.  (Horner's rule gives the same value
\\ with 514 products of that size; it was the first version of this script and is fine for small examples.)
\\ Elements of Z[pi][X]/(g) are pairs [P0, P1] of integer polynomials (P0 + pi*P1); products are reduced with the
\\ table of X^k mod g, k = 257..512.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h09_verify.gp < /dev/null       (reads fAB.gp, reduced_poly.gp)
read("fAB.gp"); read("reduced_poly.gp");
n = 257;
mk(U, V) = [Polrev(U, 'X), Polrev(V, 'X)];
add(a, b) = [a[1] + b[1], a[2] + b[2]];
mul0(a, b) = [a[1]*b[1] + 2*a[2]*b[2], a[1]*b[2] + a[2]*b[1]];             \\ unreduced product
smul(c, a) = [c[1]*a[1] + 2*c[2]*a[2], c[1]*a[2] + c[2]*a[1]];             \\ c = [c0, c1] in Z[pi]
bitsz(a) = max(vecmax(apply(x -> #binary(x), concat(Vec(a[1]), [0]))), vecmax(apply(x -> #binary(x), concat(Vec(a[2]), [0]))));
g = mk(gU, gV); Psi = mk(psiU, psiV); Gd = [deriv(g[1]), deriv(g[2])];
if(#gU != n+1 || #gV != n+1 || gU[n+1] != 1 || gV[n+1] != 0, error("g is not monic of degree n"));
if(#A != n+1 || #B != n+1 || A[n+1] != 1 || B[n+1] != 0, error("f is not monic of degree n"));
if(poldegree(Psi[1]) >= n || poldegree(Psi[2]) >= n, error("degree of Psi"));
\\ table XR[j] = X^(n-1+j) mod g, j = 1..n-1  (X^n = -(g - X^n))
low = [g[1] - 'X^n, g[2]];
XR = vector(n-1); { my(c = [-low[1], -low[2]]); XR[1] = c; for(j = 2, n-1, my(l0 = polcoef(c[1], n-1), l1 = polcoef(c[2], n-1), d = [(c[1] - l0*'X^(n-1))*'X, (c[2] - l1*'X^(n-1))*'X]);
    c = add(d, smul([l0, l1], XR[1])); XR[j] = c); }
red(a) = { my(r = [a[1] % 'X^n, a[2] % 'X^n], h = [a[1] \ 'X^n, a[2] \ 'X^n]); for(j = 0, n-2, my(c = [polcoef(h[1], j), polcoef(h[2], j)]); if(c != [0, 0], r = add(r, smul(c, XR[j+1])))); r; }
mul(a, b) = red(mul0(a, b));
print("table of X^k mod g: entries up to ", vecmax(apply(bitsz, XR)), " bits");
\\ sanity of the reduction: X^(n-1) * X = X^n mod g, and (X^200)^2 * X^112 = X^512
{ my(x200 = ['X^200, 0], a = mul(mul(x200, x200), ['X^112, 0])); if(a != XR[n-1] || mul(['X^(n-1), 0], ['X, 0]) != XR[1], error("reduction table")); }
{ my(p = nextprime(2^62), r, gp); while(p % 8 != 1 && p % 8 != 7, p = nextprime(p + 1)); r = lift(sqrt(Mod(2, p)));
  gp = Mod(g[1] + r*g[2], p); okgcd = poldegree(gcd(gp, deriv(gp))) == 0; print("gcd(g, g') = 1 modulo the prime ", p, " (pi -> ", r, "): ", okgcd); }
t0 = getwalltime();
\\ powers of Psi (id = 1) and of G (id = 2) modulo g, kept in a table
PW = Map();
pw(id, m) = { my(r); if(mapisdefined(PW, [id, m], &r), return(r)); r = if(m == 1, if(id == 1, Psi, Gd), mul(pw(id, m\2), pw(id, m - m\2))); mapput(PW, [id, m], r); r; }
\\ E(a, c) for 0 <= a < c <= n+1
E(a, c) = { my(b, r); if(c == a + 1, return([A[a+1], B[a+1]])); b = (a + c) \ 2;
  r = red(add(mul0(E(a, b), pw(2, c - b)), mul0(pw(1, b - a), E(b, c))));
  if(c - a >= 32, print("   E(", a, ", ", c, "): coefficients up to ", bitsz(r), " bits, ", (getwalltime()-t0)\1000, " s"));
  r; }
R = E(0, n + 1);
print("F(Psi, g') mod g = 0: ", R == [0, 0]);
print("done, ", (getwalltime()-t0)\1000, " s");
if(R != [0, 0] || !okgcd, print("A CHECK FAILED"); quit(1));
quit
