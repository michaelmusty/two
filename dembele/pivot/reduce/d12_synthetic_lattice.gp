\\ Synthetic LLL-reduced basis of a random lattice of dimension NN (q = 2^64, half of the coordinates free; large enough for a full LLL profile in dimension 514), written to
\\ syn.txt in fplll's format with the basis vectors as rows: test input for h14_bkz_windows.py.
\\ Usage: in an empty directory,  gp -q d12_synthetic_lattice.gp < /dev/null
NN = 514; k = NN \ 2; q = 2^64; setrand(11);
M = matrix(NN, NN, i, j, if(j <= k, if(i == j, q, 0), if(i == j, 1, if(i <= k, random(q), 0))));
t0 = getwalltime();
R = qflll(M, 3);
print("dimension ", NN, ": qflll ", getwalltime() - t0, " ms; log2 lengths of the first and last vector: ", log(norml2(R[,1]))/log(4), " ", log(norml2(R[,NN]))/log(4), "; det^(1/n) = 2^", 64.*k/NN);
system("rm -f syn.txt");
{ my(S = "["); for(j = 1, NN, S = Str(S, "[", strjoin(apply(x -> Str(x), Vec(R[,j])), " "), "]\n")); S = Str(S, "]"); write("syn.txt", S); }
quit
