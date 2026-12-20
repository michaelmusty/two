// D212. Append after Shift in the D186 pairing script.
function TwoPairings(T,S)
    u := Determinant(T[1]*S[2])/(S[3]*T[5]);
    v := Determinant(S[1]*T[2])/S[4];
    assert u ne 0 and v ne 0 and u^2 eq v^2;
    assert IsSquare(u) eq IsSquare(v);
    return <u eq v select 0 else 1, IsSquare(u) select 0 else 1>;
end function;
function SeriesOfPairs(T,S)
    signs := []; tates := [];
    for j in [0..16] do
        pair := TwoPairings(T,S);
        Append(~signs,pair[1]); Append(~tates,pair[2]);
        S := Shift(S);
    end for;
    return <signs,tates>;
end function;
for i in [0,15] do
    T := Data(i,false); Ta := Data(i,true);
    for j in [0,15] do
        S := Data(j,true); Sa := Data(j,false);
        h := SeriesOfPairs(T,S);
        assert h eq SeriesOfPairs(Ta,Sa);
        printf "D212|%o|%o|%o|%o\n",i,j,h[1],h[2];
    end for;
end for;
print "DONE|212";
quit;
