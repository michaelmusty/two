\\ Diagnostic: one stage of the staged reduction (h04_staged.gp) from a saved checkpoint, with PARI's LLL debugging
\\ output and garbage-collection messages, to see where qflll spends time and memory.
\\ The stage is M0 -> M1 (d02_param.gp); the checkpoint st_<M0>.bin is copied to dbg_<M0>.bin first.
\\ Usage (Chatelet): GPRC=gprc_st sw/pari-inst/bin/gp -q d02_debug_stage.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924;
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
read("h04_staged.gp");
read("d02_param.gp");
system(Str("rm -f dbg_*.bin; cp st_", M0, ".bin dbg_", M0, ".bin"));
setdebug("qflll", DLEV);
default(debugmem, DMEM);
GT = staged([M0, M1], "dbg");
print("finished");
quit
