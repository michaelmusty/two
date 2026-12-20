\\ Review check 7: Frobenius orders of f at the 22 rational primes of the Hecke survey, from my own factorizations.
\\ Input: fAB.gp (A, B as coefficient vectors, constant first).  For each p and each root r of 2 mod p, print the
\\ factor degrees of f mod (p, sqrt2 = r) and the order of Frob^d, d = residue degree of F = Q(zeta_32)^+ over p.
read(fabfile);
n = 257;
resdeg(p) = { my(o = znorder(Mod(p, 32))); if (o % 2 == 0, if (Mod(p, 32)^(o/2) == -1, o/2, o), o) };
{
my(pl = [7,17,31,47,97,127,191,193,223,257,353,383,449,479,577,607,641,673,769,863,929,991]);
for (i = 1, #pl,
  my(p = pl[i], d = resdeg(p), rr = lift(sqrt(Mod(2, p))), rs = vecsort([rr, p - rr]));
  for (j = 1, 2,
    my(r = rs[j], f = Mod(1, p) * Pol(Vecrev(vector(n + 1, k, A[k] + r * B[k]))), fa = factormod(f, p), dg, ord, sq);
    sq = vecmax(fa[, 2]~) == 1;
    dg = vector(#fa~, k, poldegree(fa[k, 1]));
    ord = lcm(dg); ord = ord / gcd(ord, d);
    print(p, " ", r, " d=", d, " squarefree=", sq, " degrees=", matreduce(dg), " order(Frob^d)=", ord)));
}
