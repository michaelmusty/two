\\ Summary and independent sanity checks of the reduced polynomial (runs locally, PARI/GP 2.17).
\\   g = sum (gU[i+1] + gV[i+1]*pi) X^i  over Z[pi], pi^2 = 2;   Gn = g * conj(g) in Z[X] (degree 2n).
\\ Checks: (1) disc(Gn) = 2^(odd) * (odd square), positive [the field discriminant is 2^2913];
\\         (2) for small primes p not dividing either discriminant, Gn and H = N(f) have the same factorization
\\             degrees modulo p (same field => same splitting of p);
\\         (3) gcd(g, g') = 1 modulo a prime.
\\         (4) f(Psi/g') = 0 in K[X]/(g) modulo ten 62-bit primes.
\\ Writes reduced_poly.json, reduced_norm_poly.json and reduced_map.json (decimal strings, constant term first)
\\ into the current directory.
\\ Usage: gp -q -D parisizemax=4G h10_summary.gp < /dev/null       (reads fAB.gp and reduced_poly.gp from the current directory)
read("fAB.gp"); read("reduced_poly.gp");
n = #gU - 1;
bits(v) = vecmax(apply(x -> #binary(x), v));
g0 = Polrev(gU, 'X); g1 = Polrev(gV, 'X); Gn = g0^2 - 2*g1^2;
f0 = Polrev(A, 'X); f1 = Polrev(B, 'X); H = f0^2 - 2*f1^2;
print("degree over K: ", n, "; coefficients of g: at most ", max(bits(gU), bits(gV)), " bits  (f: ", max(bits(A), bits(B)), " bits)");
print("degree over Q: ", poldegree(Gn), "; coefficients of N(g): at most ", bits(Vec(Gn)), " bits  (H = N(f): ", bits(Vec(H)), " bits)");
tb(v) = vecsum(apply(x -> if(x, #binary(x), 0), v));
print("total size in bits: g ", tb(concat(gU, gV)), ", f ", tb(concat(A, B)), "; N(g) ", tb(Vec(Gn)), ", H ", tb(Vec(H)));
print("g != conj(g) (so N(g) is irreducible over Q once g is irreducible over K): ", g1 != 0);
t0 = getwalltime();
dG = poldisc(Gn); v2 = valuation(dG, 2); od = dG / 2^v2;
print("disc N(g): sign ", sign(dG), ", 2-adic valuation ", v2, " (odd: ", v2 % 2 == 1, ", at least 2913: ", v2 >= 2913, "), odd part of ", #binary(od), " bits, a perfect square: ", issquare(abs(od)), "; ", (getwalltime()-t0)\1000, " s");
{ my(cnt = 0, bad = 0, used = List());
  forprime(p = 3, 400, my(Gp = Mod(Gn, p), Hp = Mod(H, p));
    if(poldegree(gcd(Gp, deriv(Gp))) > 0 || poldegree(gcd(Hp, deriv(Hp))) > 0, next);
    my(a = vecsort(factormod(Gn, p, 1)[,1]~), b = vecsort(factormod(H, p, 1)[,1]~));
    cnt++; listput(used, p); if(a != b, bad++; print("   MISMATCH at ", p, ": ", a, " vs ", b)));
  print("factorization degrees of N(g) and H agree modulo ", cnt - bad, " of ", cnt, " primes below 400 not dividing either discriminant: ", Vec(used)); }
{ my(p = nextprime(2^62), r, gp); while(p % 8 != 1 && p % 8 != 7, p = nextprime(p + 1)); r = lift(sqrt(Mod(2, p)));
  gp = Mod(g0 + r*g1, p); print("gcd(g, g') = 1 modulo the prime ", p, ": ", poldegree(gcd(gp, deriv(gp))) == 0); }
\\ (4) the identity f(Psi/g') = 0 in K[X]/(g), modulo primes p = +-1 mod 8 and for both square roots of 2 modulo p
\\     (a quick test; the proof over Z[pi] is h09_verify.gp or h11_verify_gmp.py)
{ my(p = 2^61, cnt = 0, ok = 1, p0 = Polrev(psiU, 'X), p1 = Polrev(psiV, 'X));
  while(cnt < 10, p = nextprime(p + 1); if(p % 8 != 1 && p % 8 != 7, next); cnt++;
    my(r = lift(sqrt(Mod(2, p))));
    for(e = 1, 2, my(rr = if(e == 1, r, p - r), gp = Mod(g0 + rr*g1, p), t = Mod(Mod(p0 + rr*p1, p), gp) / Mod(deriv(gp), gp), y = Mod(Mod(0, p), gp));
      forstep(k = n, 0, -1, y = y*t + (A[k+1] + rr*B[k+1]));
      if(y != 0, ok = 0; print("   f(Psi/g') != 0 modulo ", p))));
  print("f(Psi/g') = 0 in K[X]/(g) modulo ", cnt, " primes above 2^61, for both square roots of 2: ", ok); }
js(v) = concat(["[", strjoin(apply(x -> Str("\"", x, "\""), v), ","), "]"]);
system("rm -f reduced_poly.json reduced_norm_poly.json reduced_map.json");
write("reduced_poly.json", "{\"description\": \"g = sum_i (u_i + v_i*sqrt(2)) X^i, monic of degree ", n, "; K[X]/(g) is isomorphic to K[X]/(f), K = Q(sqrt 2)\", \"degree\": ", n, ", \"u\": ", js(gU), ", \"v\": ", js(gV), "}");
write("reduced_norm_poly.json", "{\"description\": \"N(g) = g*conj(g) in Z[X], monic of degree ", 2*n, "; coefficients, constant term first\", \"degree\": ", 2*n, ", \"coefficients\": ", js(Vecrev(Gn)), "}");
\\ reduced_map.json has the keys u, v, psi_u, psi_v of the proposals of ../height (its verify.py accepts the file)
write("reduced_map.json", "{\"description\": \"g = sum_i (u_i + v_i*sqrt(2)) X^i, monic of degree ", n, ", and Psi = sum_i (psi_u_i + psi_v_i*sqrt(2)) X^i of degree below ", n, "; in K[X]/(g) the element Psi/g' is a root of f, so T -> Psi/g' is an isomorphism K[T]/(f) -> K[X]/(g)\", \"u\": ", js(gU), ", \"v\": ", js(gV), ", \"psi_u\": ", js(psiU), ", \"psi_v\": ", js(psiV), ", \"choice\": [", RJ, ",0,0,0,0,0]}");
print("written reduced_poly.json, reduced_norm_poly.json and reduced_map.json");
quit
