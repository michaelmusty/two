\\ Shape of disc(H) for the norm polynomial H = N(f): the power of 2, and the odd part, which is the square of the
\\ odd part of the index of Z[theta] in the maximal order. Lists the primes below 500000 in that odd part (the
\\ bound polredbest uses) and the size of what is left.
\\ Usage: gp -q -D parisizemax=8G -D threadsizemax=2G -D nbthreads=4 n05_disc_shape.gp < /dev/null   (reads fAB.gp)
read("fAB.gp"); a = Polrev(A, 'x); b = Polrev(B, 'x); H = a^2 - 2*b^2;
t0 = getwalltime(); d = poldisc(H); v = valuation(d, 2); od = abs(d) >> v; sq = issquare(od, &m);
print("disc H: ", #binary(d), " bits, sign ", sign(d), ", 2-adic valuation ", v, "; odd part of ", #binary(od), " bits, a perfect square: ", sq, if(sq, Str("; its square root m has ", #binary(m), " bits"), ""), "  (", (getwalltime() - t0)/1000., " s)");
{ if(sq,
    my(t1 = getwalltime(), P = vecprod(primes([3, 500000])), F = factor(gcd(m, P))[,1]~, c = m, E);
    E = vector(#F, i, my(e = valuation(c, F[i])); c = c / F[i]^e; e);
    print("primes below 500000 dividing m, with exponents: ", vector(#F, i, [F[i], E[i]]), "; cofactor of ", #binary(c), " bits  (", (getwalltime() - t1)/1000., " s)")); }
quit
