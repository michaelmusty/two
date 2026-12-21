\\ Diagnostic: qflll on an already reduced basis (checkpoint st_<M0>.bin), to isolate the cost of the L^2 pass that
\\ PARI runs after FLATTER.  Usage (Chatelet): GPRC=gprc_st sw/pari-inst/bin/gp -q d05_l2_only.gp < /dev/null
read("d05_param.gp");
GT = read(Str("st_", M0, ".bin"));
print("dimension ", #GT, ", entries at most ", vecmax(apply(x -> #binary(x), concat(Vec(abs(GT))))), " bits");
setdebug("qflll", 4);
t0 = getwalltime();
out = qflll(GT, 3);
print("qflll on the reduced basis: ", (getwalltime() - t0)\1000, " s; unchanged: ", out == GT);
quit
