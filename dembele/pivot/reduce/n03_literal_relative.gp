\\ Literal attempt 3: PARI's relative command rnfpolredbest over K = Q(sqrt 2), applied to a monic polynomial of
\\ degree 257 over Z[pi]: the original f (INPUT=f, reads fAB.gp) or a reduced g (INPUT=g, reads reduced_poly.gp).
\\ polredbest itself accepts only polynomials over Q. rnfpolredbest forms the absolute polynomial of degree 514
\\ and calls polredbest on it (PARI 2.17.4, src/basemath/base1.c, rnfpolred_i); the script checks that this
\\ absolute polynomial is the norm. The call is capped at CAP seconds; the debug trace of the domain "nf" shows
\\ the stage reached (discriminant, order at each prime, lattice reduction).
\\ Usage: INPUT=f CAP=5400 gp -q -D parisizemax=16G -D threadsizemax=2G -D nbthreads=4 n03_literal_relative.gp < /dev/null
INPUT = getenv("INPUT"); CAP = eval(getenv("CAP"));
if(INPUT == "f", read("fAB.gp"); cU = A; cV = B, read("reduced_poly.gp"); cU = gU; cV = gV);
bits(v) = vecmax(apply(z -> #binary(numerator(z)), v));
relbits(Q) = vecmax(apply(c -> bits(Vec(lift(c))), Vec(Q)));
T = 'y^2 - 2; K = nfinit(T);
a = Polrev(cU, 'x); b = Polrev(cV, 'x); P = a + Mod('y, T)*b; N = a^2 - 2*b^2;
print("PARI ", version(), "; input ", INPUT, ": degree ", poldegree(P), " over Q(sqrt 2), coefficients up to ", max(bits(cU), bits(cV)), " bits; norm of degree ", poldegree(N), ", coefficients up to ", bits(Vec(N)), " bits");
t0 = getwalltime(); R = rnfequation(K, P);
print("absolute polynomial formed by PARI, rnfequation(K, P), equals the norm: ", R == N, "  (", (getwalltime() - t0)/1000., " s)");
setdebug("nf", 3);
t0 = getwalltime();
r = iferr(alarm(CAP, rnfpolredbest(K, P)), E, print("PARI error: ", errname(E)); -1);
el = (getwalltime() - t0)/1000.;
if(type(r) == "t_ERROR", print("rnfpolredbest(K, P): no result after ", CAP, " s"), if(r === -1, print("rnfpolredbest(K, P): ended by the error above after ", el, " s"), print("rnfpolredbest(K, P): finished in ", el, " s; coefficients of the result up to ", relbits(r), " bits"); write(Str("n03_result_", INPUT, ".gp"), "Q = ", r, ";")));
quit
