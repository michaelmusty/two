\\ Literal attempt 1: polredbest / polredabs on the degree-514 norm polynomial, no hints. Each call is time-capped.
default(parisizemax, 32000000000);
read("fAB.gp");
a = Pol(Vecrev(A)); b = Pol(Vecrev(B)); H = a^2 - 2*b^2;
print("degree ", poldegree(H), ", largest coefficient ", vecmax(apply(x->#binary(abs(x)), Vec(H))), " bits");
t0 = getwalltime(); r = alarm(3600, polredbest(H));
print("polredbest(H): ", if(type(r)=="t_ERROR", "no result after 3600 s", "finished"), "  wall ", (getwalltime()-t0)/1000., " s");
if (type(r) != "t_ERROR", write("plain_polredbest.txt", r));
t0 = getwalltime(); r = alarm(3600, polredabs(H));
print("polredabs(H): ", if(type(r)=="t_ERROR", "no result after 3600 s", "finished"), "  wall ", (getwalltime()-t0)/1000., " s");
if (type(r) != "t_ERROR", write("plain_polredabs.txt", r));
quit
