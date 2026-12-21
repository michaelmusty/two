\\ Calibration: how long does PARI 2.17 (FLATTER) take on a knapsack-type lattice of the size needed here?
\\ Lattice: columns (M,0,..,0) and (c_i, e_i), dimension 514, M of the given bit size.
\\ Usage: gp -q -D parisizemax=40G -D threadsizemax=8G -D nbthreads=8 c01_lll_calibrate.gp < /dev/null
setrand(20261220);
test(n, bits) = {
  my(M = random(2^bits) + 2^bits, B = matid(n), t0, R, mx);
  B[1,1] = M; for(i = 2, n, B[1,i] = random(M));
  t0 = getwalltime(); R = qflll(B, 3);
  mx = vecmax(vector(n, j, norml2(R[,j])));
  print("dimension ", n, ", modulus ", bits, " bits: ", (getwalltime()-t0)\1000, " s; log2 of longest vector ", logint(mx, 2)/2., " (ideal ", bits/n*1., ")");
}
test(514, 25000);
test(514, 50000);
test(514, 100000);
test(514, 200000);
test(514, 410000);
quit
