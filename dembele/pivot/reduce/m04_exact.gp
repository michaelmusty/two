\\ Exact data over Z[sqrt2] by multimodular arithmetic (primes p = +-1 mod 8 below 2^63, both square roots of 2):
\\   dB = det B   and   wk = adj(B) * (C e_k)  for the columns k listed in COLS (1-based),
\\ so that (theta/4) * l_{k} has coordinates wk / dB in the basis l = (1, theta/4, (s/4)^2 h_b).
\\ Usage: GPRC=gprc_big gp -q m04_exact.gp < /dev/null      (reads BC.gp; writes exact_adj.gp)
read("BC.gp");
n = 257; COLS = [2, 3, 4];
idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
BxM = matrix(n, n, i, j, Bx[idx(i,j)]); ByM = matrix(n, n, i, j, By[idx(i,j)]);
cx = vector(#COLS, t, vector(n, i, Cx[idx(i,COLS[t])])~); cy = vector(#COLS, t, vector(n, i, Cy[idx(i,COLS[t])])~);
bl(x) = if(x == 0, 0, #binary(abs(x)));
rowbits = vector(n, i, vecmax(vector(n, j, max(bl(BxM[i,j]), bl(ByM[i,j])))) + 2);
BOUND = vecsum(rowbits) + n*5 + 2100;     \\ generous bound for the coordinates of dB and of adj(B) c
print("coordinate bound ", BOUND, " bits");
NP = ceil((BOUND + 64) / 62.9);
pl = List(); p = 2^63; while(#pl < NP, p = precprime(p - 1); if(p % 8 == 1 || p % 8 == 7, listput(pl, p))); pl = Vec(pl);
print(#pl, " primes from ", pl[#pl], " to ", pl[1]);
export(BxM, ByM, cx, cy);
work(p) = {
  my(r = lift(sqrt(Mod(2, p))), out = vector(2), Bxp = BxM % p, Byp = ByM % p);
  for(sg = 1, 2, my(rr = if(sg == 1, r, p - r), Bp, d);
    Bp = Mod(Bxp + rr*Byp, p); d = matdet(Bp); if(d == 0, return(0));
    out[sg] = [lift(d), vector(#cx, t, lift(d * matsolve(Bp, Mod(cx[t] % p + rr*(cy[t] % p), p))))]);
  [p, r, out];
}
export(work);
t0 = getwalltime();
res = parapply(work, pl); res = select(x -> x != 0, res);
print(#res, " primes used, ", (getwalltime() - t0)\1000, " s");
crt(v) = if(#v == 1, v[1], chinese(crt(v[1..#v\2]), crt(v[#v\2+1..#v])));
\\ coordinates: a = (v+ + v-)/2, b = (v+ - v-)/(2r) mod p
coords(f) = {
  my(va = vector(#res), vb = vector(#res));
  for(t = 1, #res, my(p = res[t][1], r = res[t][2], u = f(res[t][3][1]), v = f(res[t][3][2]));
    va[t] = Mod(u + v, p)/2; vb[t] = Mod(u - v, p)/(2*r));
  [centerlift(crt(va)), centerlift(crt(vb))];
}
dB = coords(z -> z[1]);
print("det B: coordinates of ", bl(dB[1]), " and ", bl(dB[2]), " bits (bound ", BOUND, ")");
W = vector(#COLS, t, vector(n, i, coords(z -> z[2][t][i])));
print("largest coordinate of adj(B) c: ", vecmax(vector(#COLS, t, vecmax(vector(n, i, max(bl(W[t][i][1]), bl(W[t][i][2])))))), " bits; ", (getwalltime() - t0)\1000, " s");
\\ check modulo an independent prime
{ my(p = precprime(2^62), r, ok = 1); while(p % 8 != 1 && p % 8 != 7, p = precprime(p - 1)); r = lift(sqrt(Mod(2, p)));
  my(Bp = Mod(BxM + r*ByM, p), d = matdet(Bp));
  ok = ok && (d == Mod(dB[1] + r*dB[2], p));
  for(t = 1, #COLS, my(x = d * matsolve(Bp, Mod(cx[t] + r*cy[t], p))); for(i = 1, n, ok = ok && (x[i] == Mod(W[t][i][1] + r*W[t][i][2], p))));
  print("check at the independent prime ", p, ": ", if(ok, "ok", "FAILED")); }
write("exact_adj.gp", "dB=", dB, ";\nCOLS=", COLS, ";\nW=", W, ";");
quit
