// D180, stage 1: the primes p at which Omega'_5 (script 38) can have
// p-torsion are those where the relation matrix Rel drops rank mod p. They
// divide det(U*Rel*V) for every integer U, V of the right sizes
// (Cauchy-Binet). Here: gcd of NDET such determinants with random U, V.
// Files: ring_in.m, exact_lists.m. Env NDET (default 4).
SetQuitOnError(true); SetColumns(0); SetSeed(381);
load "exact_lists.m";
load "ring_in.m";
QQ := Rationals(); ZZ := Integers(); X := ir_X; n3 := 75; n4 := 105;
NDET := 4; s := GetEnv("NDET"); if #s gt 0 then NDET := StringToInteger(s); end if;
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
quad := [Prim(Eltseq(r)) : r in rows];
function DQ(q, i)
    l := [ZZ | 0 : j in [1..16]];
    for t in [1..136] do
        if q[t] ne 0 then a := pairs[t][1]; b := pairs[t][2];
            if a eq i then l[b] +:= q[t]; end if;
            if b eq i then l[a] +:= q[t]; end if;
        end if;
    end for;
    return l;
end function;
blocks := [];
for q in quad do
    Ms := [];
    for i in [1..16] do l := DQ(q, i); Append(~Ms, &+[l[j]*X[3][j] : j in [1..16] | l[j] ne 0] + ZeroMatrix(ZZ, n3, n4)); end for;
    Append(~blocks, HorizontalJoin(Ms));
end for;
Rel := VerticalJoin(blocks); delete blocks;
Fq := GF(1000003); rk := Rank(ChangeRing(Rel, Fq));
printf "S38b|Rel: %o x %o, rank %o [%o s]\n", Nrows(Rel), Ncols(Rel), rk, Cputime();
G := 0;
for k in [1..NDET] do
    repeat
        U := Matrix(ZZ, rk, Nrows(Rel), [Random(-1, 1) : i in [1..rk*Nrows(Rel)]]);
        V := Matrix(ZZ, Ncols(Rel), rk, [Random(-1, 1) : i in [1..rk*Ncols(Rel)]]);
        M := U*Rel*V;
    until Rank(ChangeRing(M, Fq)) eq rk;
    D := Determinant(M);
    G := GCD(G, D);
    printf "S38b|determinant %o: %o bits; gcd so far: %o bits [%o s]\n", k, Ilog2(Abs(D)) + 1, Ilog2(G) + 1, Cputime();
    if G lt 10^60 then printf "S38b|gcd = %o\n", Factorization(G); end if;
end for;
small := [p : p in PrimesUpTo(10^6) | G mod p eq 0];
cof := G; for p in small do while cof mod p eq 0 do cof div:= p; end while; end for;
printf "S38b|primes below 10^6 dividing the gcd: %o; cofactor %o bits\n", small, Ilog2(cof) + 1;
for e in [1..60] do b, r := IsPower(cof, e); if b and IsProbablePrime(r) then printf "S38b|cofactor = %o^%o (prime); rank of Rel modulo it: %o\n", r, e, Rank(ChangeRing(Rel, GF(r))); end if; end for;
printf "S38b|gcd = %o\n", G;
printf "S38b|rank of Rel mod p for these primes: %o\n", [<p, Rank(ChangeRing(Rel, GF(p)))> : p in small];
printf "DONE|38b [%o s]\n", Cputime();
quit;
