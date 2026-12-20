// D190. Replace just the inverse routine in the pilot copy of padic_lib.
function InvN(A)
    R := BaseRing(A); n := Nrows(A);
    X := ChangeRing(Red(A)^-1,ZZ);
    prec := 1; Nn := Valuation(#R,LIBP);
    while prec lt Nn do
        prec := Min(2*prec,Nn);
        Sprec := Integers(LIBP^prec);
        X := ChangeRing(X,Sprec);
        B := ChangeRing(ChangeRing(A,ZZ),Sprec);
        X := ChangeRing(X*(ScalarMatrix(Sprec,n,2)-B*X),ZZ);
    end while;
    X := ChangeRing(X,R);
    assert X*A eq IdentityMatrix(R,n);
    return X;
end function;
// INSERT_CORRECTIONS
    // Only the next M0 digits are used by Corr. A zero at lower
    // precision advances the exponent, without terminating the lift.
    while e lt N do
        qexp := Min(e+M0,N);
        if qexp lt N then
            Rq := Integers(p^qexp);
            F := XRes(WRing(x,Rq),Data(Rq));
        else
            F := XRes(x,DN);
        end if;
        if not WIsZero(F) then
            Update(~x,I,Corr(WCols(F,Jc),e,XinvM));
        end if;
        e := qexp; steps +:= 1;
    end while;
