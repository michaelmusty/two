// D178: exact cubic of Y over C from the output of script 32 (cc_in.m).
// A4 = alpha*Ahat, P7 = beta*Phat with Ahat, Phat primitive integer vectors
// (coordinates on cc_exps4, cc_exps7), found with a shared denominator
// (joint lattice on K ratios, then every other coordinate from that
// denominator). The cubic Yv^3 - 3*A4*Yv - P7/ell = 0 becomes, with
// Yv = (beta/alpha)*Z,   jj*Z^3 - 3*Ahat*Z - Phat/ell = 0,  jj = beta^2/alpha^3.
// jj is obtained exactly from the vanishing of the discriminant at P32 and
// compared with beta^2/alpha^3 mod p^N.
// Files: cc_in.m, exact_lists.m. Env: K (default 8), OUT (exact data, written only if everything is recognized).
SetQuitOnError(true); SetColumns(0);
started := Cputime();
load "cc_in.m";
load "exact_lists.m";
K := GetEnv("K") eq "" select 8 else StringToInteger(GetEnv("K")); OUT := GetEnv("OUT");
ZZ := Integers(); QQ := Rationals(); p := cc_p; N := cc_N; M := p^N; ZN := Integers(M); bitsM := Log(2, M);
function Centred(x) x := ZZ!x mod M; return 2*x gt M select x - M else x; end function;
function Bits(x) return Ilog2(Abs(x) + 1); end function;
function Primitive(name, co)
    co := [ZN!c : c in co];
    piv := Min([i : i in [1..#co] | (ZZ!co[i]) mod p ne 0]);
    vals := [co[i]*co[piv]^-1 : i in [1..#co]];
    idx := [i : i in [1..#co] | i ne piv and co[i] ne 0];
    dens := [];
    for blk in [0..2] do
        vs := [vals[i] : i in idx[blk*K + 1..(blk + 1)*K]];
        B := ZeroMatrix(ZZ, K + 1, K + 1);
        for i in [1..K] do B[i, i] := M; B[K + 1, i] := ZZ!vs[i]; end for;
        B[K + 1, K + 1] := 1;
        L := LLL(B);
        b := Max([Bits(c) : c in Eltseq(L[1])]); rnd := Round(bitsM*K/(K + 1));
        printf "S34|%o block %o: shortest vector %o bits (random %o)\n", name, blk + 1, b, rnd;
        if b ge rnd - 40 then return false, 0, 0, 0; end if;
        Append(~dens, Abs(L[1, K + 1]));
    end for;
    d := LCM(dens);
    printf "S34|%o: block denominators %o bits, their lcm %o bits\n", name, [Bits(x) : x in dens], Bits(d);
    nums := [Centred(d*ZZ!v) : v in vals];
    mx := Max([Bits(x) : x in nums]);
    printf "S34|%o: all %o numerators from the common denominator: largest %o bits (modulus %o bits)\n", name, #nums, mx, Round(bitsM);
    if mx gt bitsM - 200 then return false, 0, 0, 0; end if;
    assert nums[piv] eq d;
    g := GCD(nums); hat := [x div g : x in nums];
    printf "S34|%o: primitive integer vector, largest entry %o bits, smallest nonzero %o bits, zeros %o; content removed %o bits\n", name, Max([Bits(x) : x in hat]), Min([Bits(x) : x in hat | x ne 0]), #[x : x in hat | x eq 0], Bits(g);
    iu := Min([i : i in [1..#hat] | hat[i] mod p ne 0]);
    return true, hat, co[iu]*(ZN!hat[iu])^-1, Max([Bits(x) : x in hat]);
end function;
okA, Ahat, alpha, hA := Primitive("A4", cc_co4);
okP, Phat, beta, hP := Primitive("P7", cc_co7);
if okA then assert &and[ZN!cc_co4[i] eq alpha*Ahat[i] : i in [1..105]]; end if;
if okP then assert &and[ZN!cc_co7[i] eq beta*Phat[i] : i in [1..195]]; end if;
if okA and okP then
    // jj exactly: the cover is simply branched over P32, so the discriminant
    // 27*jj*(4*A^3 - jj*P^2/ell^2) vanishes at P32: jj = 4*A^3*ell^2/P^2 at P32.
    x := [QQ!c : c in P32_coordinates];
    function EvQ(co, exps) return &+[co[i]*&*[x[t]^ex[t] : t in [1..16] | ex[t] ne 0] where ex is exps[i] : i in [1..#co]]; end function;
    a32 := EvQ(Ahat, cc_exps4); p32 := EvQ(Phat, cc_exps7); l32 := &+[branch_parameter_linear_form[t]*x[t] : t in [1..16]];
    assert p32 ne 0 and l32 ne 0 and a32 ne 0;
    jq := 4*a32^3*l32^2/p32^2;
    jj := beta^2*alpha^-3;
    assert Valuation(Denominator(jq), p) eq 0;
    same := ZN!Numerator(jq)*(ZN!Denominator(jq))^-1 eq jj;
    printf "S34|jj from the branch point P32: %o / %o bits; equal to beta^2/alpha^3 mod p^%o: %o\n", Bits(Numerator(jq)), Bits(Denominator(jq)), N, same;
    printf "S34|jj numerator: small factors %o; denominator: small factors %o\n", [f : f in TrialDivision(Abs(Numerator(jq)), 10^6) | f[1] lt 10^6], [f : f in TrialDivision(Denominator(jq), 10^6) | f[1] lt 10^6];
    if same and OUT ne "" then
        PrintFile(OUT, Sprintf("// Exact cubic of Y over C (D178): cx_j*Z^3 - 3*A*Z - P/ell = 0, weight(Z) = 2;\n// A = sum cx_A[i]*x^cx_exps4[i], P = sum cx_P[i]*x^cx_exps7[i], ell = the linear form through B3.\n// Recognized from 673^%o.\ncx_exps4 := %o;\ncx_exps7 := %o;\ncx_A := %o;\ncx_P := %o;\ncx_j := %o;", N, cc_exps4, cc_exps7, Ahat, Phat, jq) : Overwrite := true);
        printf "S34|written %o\n", OUT;
    end if;
end if;
printf "DONE|34_ASSEMBLE [%o s]\n", Cputime(started);
quit;
