\\ The odd part: staged reduction of the dual lattice
\\   L = { y = (y0; y1) in Z^514 : sum_i KW_i (y0_i + KR*y1_i) = 0 mod KN }     (knap1.gp, from m05_structure.gp)
\\ for the quadratic form T2 = |R y|^2 (geom.bin, from g01_geometry.gp), R scaled by 2^924 and rounded.
\\ Checkpoints st_<m>.bin (matrix Rt[1..m,1..m]*Y_m); the schedule is read from h05_sched.gp; final result lll_final_sf.bin.
\\ Variant: from the checkpoint of dimension 350 (copied to sf_350.bin) in steps of 16 coordinates; tag sf.
\\ Usage (Chatelet): GPRC=gprc_st sw/pari-inst/bin/gp -q h05c_run_from350.gp < /dev/null
read("knap1.gp"); G = read("geom.bin"); R = G[2];
n = 257; N = 2*n; PSC = 924;
if(KJ != 1, error("pivot is not the first coordinate"));
Rt = matrix(N, N, i, j, if(i > j, 0, round(R[i,j] << PSC)));
w = concat(KW, vector(n, i, KR*KW[i] % KN));
iw = 1/Mod(w[1], KN); g = vector(N, j, lift(Mod(w[j], KN)*iw));
if(g[1] != 1, error("g_1 is not 1"));
print("modulus ", #binary(KN), " bits; scaled R: diagonal bits min ", vecmin(vector(N, i, #binary(Rt[i,i]))), ", max ", vecmax(vector(N, i, #binary(Rt[i,i]))));
read("h04_staged.gp");
read("h05c_sched.gp");
GT = staged(SCHED, "sf");
system("rm -f lll_final_sf.bin"); writebin("lll_final_sf.bin", GT);    \\ writebin appends to an existing file
print("finished");
quit
