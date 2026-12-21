\\ Exact test of the congruence in knap1.gp: for y in Z[pi]^257 with sum_i KW_i*(y0_i + KR*y1_i) = 0 mod KN, the element
\\ xi = sum_i y_i l_i^* must pair with (theta/4)*l_k (k = 1,2,3) into Z[pi][1/2]; a vector violating the congruence must not.
\\ Usage: GPRC=gprc_big gp -q k01_check_congruence.gp < /dev/null
read("exact_adj.gp"); read("knap1.gp");
n = 257; setrand(7);
N = dB[1]^2 - 2*dB[2]^2; No = abs(N) >> valuation(N, 2);
mul(u, v) = [u[1]*v[1] + 2*u[2]*v[2], u[1]*v[2] + u[2]*v[1]];
pairing_ok(y0, y1, k) = { my(z = [0, 0], zz);
  for(i = 1, n, z += mul([y0[i], y1[i]], W[k][i]));
  zz = mul(z, [dB[1], -dB[2]]);             \\ z * conj(dB); z/dB = zz/N(dB)
  (zz[1] % No == 0) && (zz[2] % No == 0); }
{
  for(trial = 1, 3,
    my(y0 = vector(n, i, random(2^64) - 2^63), y1 = vector(n, i, random(2^64) - 2^63), sm, ok, bad);
    sm = sum(i = 2, n, KW[i]*(y0[i] + KR*y1[i])) + KW[1]*KR*y1[1];
    y0[1] = lift(-Mod(sm, KN) / Mod(KW[1], KN));
    ok = vector(#COLS, k, pairing_ok(y0, y1, k));
    y0[1] += 1; bad = vector(#COLS, k, pairing_ok(y0, y1, k));
    print("trial ", trial, ": vector in the lattice pairs integrally with the three elements: ", ok, ";  after adding 1 to one coordinate: ", bad));
}
quit
