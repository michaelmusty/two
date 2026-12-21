\\ Test of the patched build (d09_patch_gc.py): repeat the stage 257 -> 300 from the stock checkpoint st_257.bin
\\ and compare with the stock result st_300.bin.  The patch only changes when garbage is collected, so the
\\ result must be identical.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q d10_gc_test.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924;
if(KJ != 1, error("pivot is not the first coordinate"));
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
if(g[1] != 1, error("g_1 is not 1"));
read("h04_staged.gp");
system("rm -f gct_*.bin; cp st_257.bin gct_257.bin");
setdebug("qflll", 3);
GT = staged([257, 300], "gct");
S = read("st_300.bin");
print("same as the stock result st_300.bin: ", GT == S);
quit
