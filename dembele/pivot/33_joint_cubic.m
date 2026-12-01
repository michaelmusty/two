// D178: joint recognition of the coordinates of A4 and P7 (output of script
// 32) with a shared denominator. For k ratios v_i = n_i/d (mod M = p^N) the
// lattice spanned by M*e_i and (v_1, .., v_k, 1) contains (n_1, .., n_k, d);
// a random residue gives vectors of about N*log2(p)*k/(k+1) bits.
// Env: IN (output of script 32), K (number of ratios per test, default 8).
SetQuitOnError(true); SetColumns(0);
started := Cputime();
load "cc_in.m";
K := GetEnv("K") eq "" select 8 else StringToInteger(GetEnv("K"));
ZZ := Integers(); p := cc_p; N := cc_N; M := p^N; ZN := Integers(M); bitsM := Log(2, M);
procedure Joint(name, co, K)
    co := [ZN!c : c in co];
    piv := Min([i : i in [1..#co] | (ZZ!co[i]) mod p ne 0]);
    vals := [co[i]*co[piv]^-1 : i in [1..#co] | i ne piv and co[i] ne 0];
    printf "S33|%o: %o nonzero coordinates besides the pivot %o\n", name, #vals, piv;
    for blk in [0..2] do
        vs := vals[blk*K + 1..(blk + 1)*K];
        B := ZeroMatrix(ZZ, K + 1, K + 1);
        for i in [1..K] do B[i, i] := M; B[K + 1, i] := ZZ!vs[i]; end for;
        B[K + 1, K + 1] := 1;
        L := LLL(B);
        b := Max([Ilog2(Abs(c) + 1) : c in Eltseq(L[1])]);
        rnd := Round(bitsM*K/(K + 1));
        printf "S33|  %o, block %o (k = %o): shortest vector %o bits (random: %o)%o [%o s]\n", name, blk + 1, K, b, rnd, b lt rnd - 40 select "  BELOW RANDOM" else "", Cputime(started);
        if b lt rnd - 40 then
            d := Abs(L[1, K + 1]);
            printf "S33|  denominator %o bits; small prime factors %o\n", Ilog2(d) + 1, [f : f in TrialDivision(d, 10^6) | f[1] lt 10^6];
        end if;
    end for;
end procedure;
Joint("A4", cc_co4, K);
Joint("P7", cc_co7, K);
printf "DONE|33_JOINT_CUBIC [%o s]\n", Cputime(started);
quit;
