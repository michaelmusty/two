// Reuse the setup and determinant in script 51 for one script-12 shard.
body := Read(GetEnv("VB"));
i0 := Position(body,"<"); j0 := #body;
while body[j0] ne ">" do j0 -:= 1; end while;
recs := eval ("[* " cat body[i0..j0] cat " *]");
function DecKE(c)
    s := Intseq(c,p); s cat:= [0 : j in [#s+1..17]];
    return K!s;
end function;
printf "S52|modulus %o\n", [Integers()!c : c in Coefficients(DefiningPolynomial(K))];
YK := ChangeRing(Y,K);
for rec in recs do
    co := Matrix(K,[[DecKE(c) : c in rec[3][i]] : i in [1,2,4]]);
    gv := co*YK;
    w := Weil(gv[1],gv[2],gv[3]);
    printf "VALUE|673|%o|%o|%o\n",rec[1],rec[2],[Integers()!c : c in Eltseq(w)];
end for;
printf "S52|%o records [%o s]\n",#recs,Cputime(t0);
print "DONE|52_Y_ORBITS";
quit;
