\\ Review check 3a: compare the fast formulas with the determinants S_0, S_1 exactly as defined in
\\ D193 section 2 (rows X^i f, i=n-2-j..0, then X^i g, i=n-1-j..0; columns X^(2n-2-j)..X^j).
read(inp);
Sj(f, g, n, j) =
{
  my(N = 2*n - 1 - 2*j, M = matrix(N, N), row = 0);
  forstep (i = n-2-j, 0, -1, row++; my(h = x^i * f); for (c = 1, N, M[row, c] = polcoef(h, 2*n-2-j - (c-1))));
  forstep (i = n-1-j, 0, -1, row++; my(h = x^i * g); for (c = 1, N, M[row, c] = polcoef(h, 2*n-2-j - (c-1))));
  if (row != N, error("row count"));
  matdet(M);
}
{
my(fA = Polrev(A), fB = Polrev(B), n = 257);
foreach([2^63 - 25, 2^62 + 135, 1000000007, 257, 17], p0,
  my(p = p0);
  until (isprime(p) && (p % 8 == 1 || p % 8 == 7), p++);
  my(r = lift(sqrt(Mod(2, p))));
  for (k = 1, 2,
    my(rr = if (k == 1, r, p - r), f = (fA + rr * fB) * Mod(1, p), g = f', D, V, J, S0, S1);
    S0 = Sj(f, g, n, 0); S1 = Sj(f, g, n, 1);
    D = polresultant(f, g);
    if (D != 0, V = lift(Mod(g, f)^(-1)); J = D * polcoef(V, 256), J = "n/a (D=0 mod p)");
    print("p=", p, " sqrt2=", rr, "  S0==Res(f,f'): ", S0 == D, "   S1==D*[X^256](1/f' mod f): ", if (type(J) == "t_STR", J, S1 == J), "   S0=", lift(S0), " S1=", lift(S1));
  );
);
}
