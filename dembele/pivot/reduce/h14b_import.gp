\\ Import of the result of h14_bkz_windows.py.  Reads primal.bin = [T, Xr, ...] (h07_primal.gp) and the unimodular
\\ matrix BKZU (primal_rows.txt.U.gp; new basis vector j = sum_k BKZU[j,k] * old basis vector k), and writes
\\ bkz/primal.bin = [T * BKZU~, Xr * BKZU~] in the same format; h07b_table.gp, run in that directory, then adds
\\ the table, and h08_exact.gp is run there.
\\ The output directory is bkz, or the value of the environment variable BKZDIR.
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h14b_import.gp < /dev/null
default(realprecision, 600);
OUT = getenv("BKZDIR"); if(type(OUT) != "t_STR", OUT = "bkz");
Pm = read("primal.bin"); T = Pm[1]; Xr = Pm[2]; N = #Xr; n = N \ 2;
read("primal_rows.txt.U.gp");
if(matsize(BKZU) != [N, N], error("size of BKZU"));
{ my(p = nextprime(2^62), d = lift(matdet(Mod(BKZU, p)))); if(d != 1 && d != p - 1, print("A CHECK FAILED: BKZU is not unimodular"); quit(1)); print("BKZU unimodular (determinant modulo a prime): 1"); }
T2 = T * BKZU~; X2 = Xr * BKZU~;
rl0 = vector(N, j, log(norml2(Xr[,j]))/log(4)); rl = vector(N, j, log(norml2(X2[,j]))/log(4));
{ print("log2 T2-length of the basis elements: before min ", precision(vecmin(rl0), 9), ", median ", precision(vecsort(rl0)[n], 9), ", max ", precision(vecmax(rl0), 9),
      "; after min ", precision(vecmin(rl), 9), ", median ", precision(vecsort(rl)[n], 9), ", max ", precision(vecmax(rl), 9)); }
{ my(ok = abs(log(abs(matdet(X2)))/log(2) - log(abs(matdet(Xr)))/log(2)) < 1e-50); print("covolume unchanged: ", ok); if(!ok, print("A CHECK FAILED: covolume"); quit(1)); }
system(Str("mkdir -p ", OUT, "; rm -f ", OUT, "/primal.bin.tmp")); writebin(Str(OUT, "/primal.bin.tmp"), [T2, X2]); system(Str("mv -f ", OUT, "/primal.bin.tmp ", OUT, "/primal.bin"));
print("written ", OUT, "/primal.bin = [T * BKZU~, Xr * BKZU~]");
quit
