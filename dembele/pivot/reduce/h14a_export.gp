\\ Export of the reduced basis of the maximal order (primal.bin, from h07_primal.gp) for h14_bkz_windows.py:
\\ primal_rows.txt, in fplll's format, row j = round(2^100 * embedding vector of the j-th basis element).
\\ Usage (Chatelet): GPRC=gprc_gc sw/pari-gc-inst/bin/gp -q h14a_export.gp < /dev/null
default(realprecision, 600);
Pm = read("primal.bin"); Xr = Pm[2]; N = #Xr;
system("rm -f primal_rows.txt");
write1("primal_rows.txt", "[");
for(j = 1, N, write("primal_rows.txt", "[", strjoin(apply(x -> Str(round(x << 100)), Vec(Xr[,j])), " "), "]"));
write("primal_rows.txt", "]");
print("written: ", N, " rows; entries up to ", vecmax(apply(x -> #binary(round(abs(x) << 100)), concat(Vec(Xr)))), " bits");
quit
