\\ Literal attempt 2: tell PARI that only the prime 2 matters ([H,[2]]). Steps timed separately, each time-capped.
default(parisizemax, 32000000000);
read("fAB.gp");
a = Pol(Vecrev(A)); b = Pol(Vecrev(B)); H = a^2 - 2*b^2;
t0 = getwalltime(); r = alarm(14400, nfbasis([H, [2]]));
print("nfbasis([H,[2]]): ", if(type(r)=="t_ERROR", "no result after 14400 s", "finished"), "  wall ", (getwalltime()-t0)/1000., " s");
if (type(r) != "t_ERROR", write("two_nfbasis.txt", r));
t0 = getwalltime(); r = alarm(28800, polredbest([H, [2]]));
print("polredbest([H,[2]]): ", if(type(r)=="t_ERROR", "no result after 28800 s", "finished"), "  wall ", (getwalltime()-t0)/1000., " s");
if (type(r) != "t_ERROR", write("two_polredbest.txt", r); print("largest coefficient of result: ", vecmax(apply(x->#binary(abs(x)), Vec(r))), " bits"));
quit
