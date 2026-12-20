\\ Review check 8: independent test of identity (1) of group-d196.md at one prime and embedding:
\\   P(x,y)^3 = b(x) b(y)  for all pairs of distinct roots x,y of f in the algebraic closure of F_p,
\\ with P, b built from the definitions in section 2 of the note:
\\   d = det B, G(X) = adj(XB-4C) B e_0, P = G(X)^t T G(Y), b = d^2 f'(X)^2 G(X)^t c.
\\ Input: variable casefile (written by r05_reduce.py). Roots are taken in an explicit finite field;
\\ no transform, no coefficient pairing, no use of the other session's code.
read(casefile);
{
my(n = 257, f, Bp, Cp, Tp, cp, d, F, K, v, Hm, G, t, Mt, lhs, rhs, PP, bc, fa, degs, dmax, phi, g, reps, roots, nr, fp, bval, fails, pairs, tally, ctl);
f = Polrev(fv) * Mod(1, p);
if (poldegree(f) != n || polcoef(f, n) != 1, error("f"));
Bp = Bm * Mod(1, p); Cp = Cm * Mod(1, p); Tp = Tm * Mod(1, p); cp = cv~ * Mod(1, p);
if (Bp != Bp~ || Cp != Cp~ || Tp != Tp~, error("symmetry"));
d = matdet(Bp);
print("p=", p, " sqrt2=", r2, " omega=", om, "  det B mod p = ", lift(d));
if (d == 0, print("RESULT skipped: det B = 0 mod p"); quit);
F = Bp^(-1) * (4 * Cp);
K = matrix(n, n); v = vectorv(n); v[1] = Mod(1, p);
for (j = 1, n, K[, j] = v; v = F * v);
print("  Krylov matrix invertible: ", matdet(K) != 0, ";  f(F) e_0 = 0: ", v + K * vectorv(n, i, polcoef(f, i - 1)) == vectorv(n), ";  charpoly(F) = f: ", charpoly(F) == f);
Hm = matrix(n, n, i, l, if (i + l - 1 <= n, polcoef(f, i + l - 1), 0));
G = d * K * Hm;                                   \\ G(X)_a = sum_l G[a,l] X^(l-1)
forstep (k = 1, 3, 1,                             \\ compare with the definition adj(XB-4C) B e_0 at random points
  t = Mod(random(p), p); Mt = t * Bp - 4 * Cp;
  lhs = matdet(Mt) * (Mt^(-1) * Bp[, 1]); rhs = G * vectorv(n, l, t^(l - 1));
  if (lhs != rhs, error("G does not match adj(XB-4C)Be0")));
print("  G(X) = adj(XB-4C) B e_0 confirmed at 3 random points");
PP = lift(G~ * Tp * G);                           \\ P(X,Y) = sum PP[i,j] X^(i-1) Y^(j-1)
bc = lift(G~ * cp);                               \\ G(X)^t c = sum bc[j] X^(j-1)
fa = factor(f); degs = vector(#fa~, i, poldegree(fa[i, 1]));
if (vecmax(fa[, 2]) > 1, print("RESULT skipped: f not squarefree mod p"); quit);
dmax = vecmax(degs);
print("  factor degrees of f mod p: ", matreduce(degs));
phi = 0;
if (lcm(degs) == dmax,
  for (i = 1, #degs, if (degs[i] == dmax && phi == 0, phi = fa[i, 1])); g = ffgen(phi, 'a),
  g = ffgen([p, lcm(degs)], 'a));                \\ mixed degrees: all roots lie in F_{p^lcm}
print("  working in F_{p^", lcm(degs), "}");
reps = List(); roots = List();
for (i = 1, #degs,
  my(rt);
  if (fa[i, 1] == phi, rt = g,
      degs[i] == 1, rt = -polcoef(fa[i, 1], 0) * g^0,
      my(gi = ffgen(fa[i, 1], 'c)); rt = ffmap(ffembed(gi, g), gi));
  if (subst(lift(fa[i, 1]), 'x, rt) != 0, error("root"));
  listput(reps, rt);
  my(y = rt); for (k = 1, degs[i], listput(roots, y); y = y^p);
  if (y != rt, error("orbit")));
nr = #roots;
if (nr != n || #Set(Vec(roots)) != n, error("roots not distinct"));
fp = lift(f');
bval = vector(nr, k, lift(d)^2 * subst(fp, 'x, roots[k])^2 * subst(Polrev(bc), 'x, roots[k]));
if (#select(z -> z == 0, bval), print("  WARNING: b vanishes at some root"));
fails = 0; pairs = 0; tally = Map(); ctl = 0;
my(tab = vector(#reps));
for (a = 1, #reps,
  my(xa = reps[a], xp = vector(n), u, U, ba);
  xp[1] = g^0; for (i = 2, n, xp[i] = xp[i - 1] * xa);
  u = xp * PP;                                    \\ u[j] = sum_i xa^(i-1) PP[i,j]
  U = Polrev(u, 'z);
  ba = lift(d)^2 * subst(fp, 'x, xa)^2 * subst(Polrev(bc), 'x, xa);
  tab[a] = vector(nr, k, subst(U, 'z, roots[k]));
  for (k = 1, nr,
    if (roots[k] == xa, next);
    pairs++;
    if (tab[a][k]^3 != ba * bval[k], fails++);
    if (tab[a][k]^3 == (ba + 1) * bval[k], ctl++)));
print("  pairs (orbit representative x, root y != x) tested: ", pairs, "   failures of P(x,y)^3 = b(x) b(y): ", fails, "   (negative control, b(x) replaced by b(x)+1: ", pairs - ctl, " of ", pairs, " fail)");
\\ ratios R = P(x,u)P(y,v)/(P(x,v)P(y,u)) with x, y the first two orbit representatives (if two exist)
if (#reps >= 2,
  my(cnt = [0, 0, 0, 0], idx = List(), w = Mod(om, p));
  for (k = 1, nr, if (roots[k] != reps[1] && roots[k] != reps[2], listput(idx, k)));
  for (i = 1, min(#idx, 60), for (j = i + 1, min(#idx, 60),
    my(R = tab[1][idx[i]] * tab[2][idx[j]] / (tab[1][idx[j]] * tab[2][idx[i]]));
    if (R == 1, cnt[1]++, R == lift(w), cnt[2]++, R == lift(w^2), cnt[3]++, cnt[4]++)));
  print("  ratios R(x,y,u,v) over sampled (u,v): equal to 1: ", cnt[1], ", omega: ", cnt[2], ", omega^2: ", cnt[3], ", other: ", cnt[4]));
print("RESULT ", if (fails == 0 && pairs > 0, "PASS", "FAIL"), " p=", p, " sqrt2=", r2, " omega=", om);
}
