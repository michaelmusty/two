\\ Staged reduction of the lattice  L = { y in Z^N : sum_j g_j y_j = 0 mod KN },  g_1 = 1,  for the quadratic form |Rt*y|^2
\\ (Rt upper triangular, integral).  Coordinates are added in batches: L_m = L restricted to the first m coordinates has
\\ determinant KN for every m, so the numbers in a reduced basis of L_m have about log2(KN)/m bits more than the scale of
\\ Rt, and no matrix with huge entries is ever formed in large dimension (the direct reduction overflowed a 48 GB stack).
\\   staged(g, KN, Rt, sched, tag): sched = increasing list of dimensions ending with N; checkpoints tag_<m>.bin = Y_m.
\\ Each stage: Y_m (reduced basis of L_m), new vectors (v_j; e_j) with v_j = -g_j e_1 reduced modulo L_m, LLL (FLATTER).
stage(Y, g, KN, Rt, m2) = {
  my(m = #Y, k = m2 - m, e1, KZ, A, V, Ys, Gm, GT, Y2, R2, t0 = getwalltime(), t1);
  e1 = vectorv(m, i, i == 1);
  KZ = matsolve(Y, e1) * KN;                               \\ integral: KN * (first column of Y^-1)
  if(denominator(KZ) != 1, error("KN * Y^-1 e_1 is not integral"));
  A = matrix(m, k, i, j, centerlift(Mod(-g[m+j] * KZ[i], KN)));
  V = (Y * A) / KN; if(denominator(V) != 1, error("new vectors are not integral"));
  Ys = matconcat([Y, V; matrix(k, m), matid(k)]);
  R2 = Rt[1..m2, 1..m2];
  Gm = R2 * Ys;
  t1 = getwalltime();
  GT = qflll(Gm, 3);
  Y2 = matsolve(R2, GT); if(denominator(Y2) != 1, error("reduced basis is not integral"));
  if(#Y2 != m2 || ((g[1..m2] * Y2) % KN) != vector(m2), error("reduced basis violates the congruence"));
  print("stage ", m, " -> ", m2, ": setup ", (t1 - t0)\1000, " s, reduction ", (getwalltime() - t1)\1000, " s; entries of the reduced basis: at most ",
        vecmax(apply(x -> #binary(x), concat(Vec(abs(Y2))))), " bits; log2 |Rt*y|: min ", round(log(vecmin(vector(m2, j, norml2(GT[,j]))))/log(4)),
        ", max ", round(log(vecmax(vector(m2, j, norml2(GT[,j]))))/log(4)));
  Y2;
}
staged(g, KN, Rt, sched, tag) = {
  my(Y = Mat(KN), start = 1);
  \\ resume from the largest checkpoint, if any
  forstep(i = #sched, 1, -1, my(F = Str(tag, "_", sched[i], ".bin"), ok = 0);
    iferr(Y = read(F); ok = 1, E, ok = 0);
    if(ok, start = i + 1; print("resuming after dimension ", sched[i]); break));
  for(i = start, #sched, Y = stage(Y, g, KN, Rt, sched[i]); writebin(Str(tag, "_", sched[i], ".bin"), Y));
  Y;
}
