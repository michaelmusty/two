\\ Stage timing for attempt 3: the maximal-order step alone, exactly as polredbest calls it on a polynomial
\\ (nfmaxord with the trial-division bound 500000; base1.c, nfinit_basic_partial), applied to N(g).
\\ If the order found has discriminant 2^2913, it is the maximal order, whatever the unfactored cofactor is.
\\ Usage: CAP=7200 gp -q -D parisizemax=16G n04_stage_order.gp < /dev/null      (reads reduced_poly.gp)
CAP = eval(getenv("CAP"));
read("reduced_poly.gp");
a = Polrev(gU, 'x); b = Polrev(gV, 'x); N = a^2 - 2*b^2;
print("PARI ", version(), "; N(g) of degree ", poldegree(N));
setdebug("nf", 3);
t0 = getwalltime();
r = iferr(alarm(CAP, nfbasis([N, 500000], &dK)), E, print("PARI error: ", errname(E)); -1);
el = (getwalltime() - t0)/1000.;
if(type(r) == "t_ERROR", print("nfbasis([N, 500000]): no result after ", CAP, " s"), if(r === -1, print("nfbasis([N, 500000]): ended by the error above after ", el, " s"), v = valuation(dK, 2); print("nfbasis([N, 500000]): finished in ", el, " s; discriminant of the order found: 2^", v, " times an odd number of ", #binary(abs(dK) >> v), " bits; equal to 2^2913: ", abs(dK) == 2^2913, "; largest denominator in the basis: ", vecmax(apply(z -> #binary(denominator(content(z))), r)), " bits")));
quit
