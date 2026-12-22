\\ An order of odd index over Z[alpha], alpha a root of N = N(g), whose discriminant is a power of 2. From N alone,
\\ and without the factorization of the odd part of disc N, it proves that Q[X]/(N) is unramified at every odd prime.
\\ PARI's nfbasis reaches an order of this discriminant by treating the unfactored part of disc N as a prime
\\ (n04_stage_order.gp), which is not a proof. Here the ring property is checked directly.
\\
\\ Checked, all exact:
\\   1. disc N = +-2^e M^2 with M odd.
\\   2. An integer r with N(r) = 0 mod M. Let U = N/(X - r) mod M: monic of degree deg N - 1, coefficients in [0, M).
\\      Then N = (X - r) U + M W with W in Z[X].
\\   3. An integer s with U^2 = s M U modulo (M^2, N).
\\ Then gamma = U(alpha)/M satisfies (alpha - r) gamma = -W(alpha) and gamma^2 = s gamma + (an element of Z[alpha]),
\\ so L = Z[alpha] + Z gamma is a ring. U is monic of degree deg N - 1, so k gamma lies in Z[alpha] only if M divides k:
\\ the index of Z[alpha] in L is M, and disc L = disc N / M^2 = +-2^e.
\\
\\ How r is found (the proof does not depend on it): N has a double root modulo each prime q dividing M. For
\\ q < 500000 it is the root of gcd(N, N') mod q. For the rest c of M, of unknown factorization, Euclid's algorithm
\\ is run modulo c; it would stop with a factor of c if a leading coefficient were not invertible.
\\ Usage: gp -q -D parisizemax=16G n06_odd_order.gp < /dev/null     (reads reduced_poly.gp, writes odd_order.json)
read("reduced_poly.gp");
a = Polrev(gU, 'x); b = Polrev(gV, 'x); N = a^2 - 2*b^2; n = poldegree(N);
print("PARI ", version(), "; N = N(g) of degree ", n, ", coefficients up to ", vecmax(apply(z -> #binary(z), Vec(N))), " bits");
t0 = getwalltime(); d = poldisc(N); e = valuation(d, 2); od = abs(d) >> e; sq = issquare(od, &M);
print("1. disc N: sign ", sign(d), ", 2^", e, " times an odd number of ", #binary(od), " bits, a perfect square: ", sq, "  (", (getwalltime() - t0)\1000, " s)");
if(!sq, print("FAIL: the odd part of the discriminant is not a square"); quit(1));
{
  my(P = 1, sp, gq, v, gc, z);
  forprime(p = 3, 500000, P *= p);
  sp = factor(gcd(M, P))[,1]~; c = M; rs = List();
  for(i = 1, #sp,
    v = valuation(M, sp[i]); c /= sp[i]^v;
    gq = gcd(Mod(1, sp[i])*N, Mod(1, sp[i])*N');
    if(v != 1 || poldegree(gq) != 1, print("FAIL: at the prime ", sp[i], " the exponent in M is ", v, " and gcd(N, N') has degree ", poldegree(gq), "; this script treats exponent 1 and degree 1 only"); quit(1));
    listput(rs, -polcoef(gq, 0)/polcoef(gq, 1)));
  print("   M has ", #binary(M), " bits; primes below 500000 in M: ", sp, "; the rest c has ", #binary(c), " bits");
  if(c > 1,
    t0 = getwalltime();
    gc = iferr(gcd(Mod(1, c)*N, Mod(1, c)*N'), E,
      print("FAIL: Euclid's algorithm modulo c stopped with the error ", errname(E));
      if(errname(E) == "e_INV", z = gcd(lift(component(E, 2)), c); print("   it met a factor of c of ", #binary(z), " bits"));
      quit(1));
    if(poldegree(gc) != 1, print("FAIL: gcd(N, N') modulo c has degree ", poldegree(gc)); quit(1));
    listput(rs, -polcoef(gc, 0)/polcoef(gc, 1));
    print("   gcd(N, N') modulo c has degree 1  (", (getwalltime() - t0)\1000, " s)"));
  r = lift(chinese(Vec(rs)));
}
t0 = getwalltime();
ok2 = (r >= 0 && r < M && subst(N, 'x, Mod(r, M)) == 0);
qr = divrem(Mod(1, M)*N, 'x - r); U = lift(qr[1]);
ok2 = ok2 && lift(qr[2]) == 0 && poldegree(U) == n - 1 && pollead(U) == 1;
W = (N - ('x - r)*U)/M; ok2 = ok2 && denominator(content(W)) == 1;
print("2. r of ", #binary(r), " bits with N(r) = 0 mod M; U monic of degree ", poldegree(U), "; N = (X - r) U + M W with W integral: ", ok2);
M2 = M^2; S = lift((Mod(1, M2)*U)^2 % (Mod(1, M2)*N));
ok3 = (S % M == 0); T = S/M; ok3 = ok3 && denominator(content(T)) == 1;
s = polcoef(T, n - 1) % M; ok3 = ok3 && ((T - s*U) % M == 0);
print("3. s of ", #binary(s), " bits with U^2 = s M U modulo (M^2, N): ", ok3, "  (", (getwalltime() - t0)\1000, " s)");
if(!(ok2 && ok3), print("FAIL"); quit(1));
print("PASS: Z[alpha] + Z U(alpha)/M is a ring of index M over Z[alpha]; its discriminant is ", if(sign(d) > 0, "", "-"), "2^", e);
system("rm -f odd_order.json");
write("odd_order.json", "{\"degree\": ", n, ", \"disc_sign\": ", sign(d), ", \"disc_two_exponent\": ", e, ", \"M_bits\": ", #binary(M), ", \"r\": \"", r, "\", \"s\": \"", s, "\"}");
quit
