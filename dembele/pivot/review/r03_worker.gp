\\ Review check 3 worker. Variables lo, hi, out, inp must be set before read().
\\ For each prime p in [lo,hi] with 2 a square mod p, and both roots r of 2:
\\   D = Res(f, f') mod p,   J = D * [X^256] (f'^(-1) mod f) mod p   (f = A + r B)
\\ and writes the coordinates of D = aD + bD*sqrt2, J = aJ + bJ*sqrt2 mod p.
read(inp);
{
my(fA = Polrev(A), fB = Polrev(B), F = fileopen(out, "w"), cnt = 0, skipped = 0);
forprime(p = lo, hi,
  if (p % 8 != 1 && p % 8 != 7, next);
  my(r = lift(sqrt(Mod(2, p))), Ap = fA * Mod(1, p), Bp = fB * Mod(1, p), res = vector(2), ok = 1);
  if (lift(Mod(r, p)^2 - 2) != 0, error("bad sqrt"));
  for (k = 1, 2,
    my(rr = if (k == 1, r, p - r), f = Ap + rr * Bp, g = f', D, V);
    D = polresultant(f, g);
    if (D == 0, ok = 0; break);
    V = lift(Mod(g, f)^(-1));
    res[k] = [D, D * polcoef(V, 256)];
  );
  if (!ok, skipped++; next);
  my(i2 = Mod(1, p) / 2, ir = Mod(1, p) / (2 * r));
  filewrite(F, Str(p, " ", r, " ",
     lift((res[1][1] + res[2][1]) * i2), " ", lift((res[1][1] - res[2][1]) * ir), " ",
     lift((res[1][2] + res[2][2]) * i2), " ", lift((res[1][2] - res[2][2]) * ir)));
  cnt++;
);
fileclose(F);
print("done ", lo, " ", hi, " primes ", cnt, " skipped ", skipped);
}
