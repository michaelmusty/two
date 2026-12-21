\\ Staged reduction of  L = { y in Z^N : sum_j g_j y_j = 0 mod KN },  g_1 = 1,  for the quadratic form |Rt*y|^2,
\\ Rt upper triangular with integer entries.  Needs the globals g, KN, Rt.
\\
\\ L_m = L restricted to the first m coordinates has index KN in Z^m for every m.  The state is GT = Rt[1..m,1..m] * Y_m
\\ for a reduced basis Y_m of L_m (Y_m itself is never formed).  A stage m -> m2 appends, for each new coordinate j,
\\ the vector (v_j; e_j) with v_j = -g_j e_1 reduced modulo L_m, and reduces (PARI's qflll, FLATTER, in place).
\\ The numbers stay near log2(KN)/m bits above the scale of Rt, so no huge matrix appears in large dimension
\\ (the direct reduction of the 514-dimensional matrix with a 408,913-bit first row overflowed a 48 GB stack).
\\
\\ Checks in every stage: KN*Y^-1 e_1 integral; new vectors integral; det(GT) = +-KN*prod Rt_ii modulo a 62-bit prime;
\\ three columns pulled back by exact back substitution are integral and satisfy the congruence.
backsub(R2, c) = { my(m = #c, y = vectorv(m)); forstep(i = m, 1, -1, my(s = c[i] - sum(j = i+1, m, R2[i,j]*y[j]));
    if(s % R2[i,i], error("back substitution: not integral")); y[i] = s / R2[i,i]); y; }
stage(GT, m2) = {
  my(m = #GT, k = m2 - m, z, KZ, A, P, W, QB, Q, iK, Gm, out, t0 = getwalltime(), t1, t2, p, dd, ln);
  z = matsolve(GT, vectorv(m, i, i == 1));
  KZ = (KN * Rt[1,1]) * z; if(denominator(KZ) != 1, error("KN * Y^-1 e_1 is not integral"));
  QB = vecmax(apply(x -> #binary(x), concat(Vec(abs(GT))))) + #binary(m) + 3; Q = 2^QB; iK = lift(1/Mod(KN, Q));
  \\ columns of W: Rt[1..m,1..m] * Y_m * (a_j / KN), a_j = centred residue of -g_j*KZ mod KN;  |W| < m/2 * max|GT| < Q/2
  A = matrix(m, k, i, j, (centerlift(Mod(-g[m+j] * KZ[i], KN)) * iK) % Q);
  P = (GT * A) % Q; W = matrix(m, k, i, j, centerlift(Mod(P[i,j], Q)));
  Gm = matconcat([GT, W + Rt[1..m, m+1..m2]; matrix(k, m), Rt[m+1..m2, m+1..m2]]);
  t1 = getwalltime();
  out = qflll(Gm, 3);
  t2 = getwalltime();
  if(#out != m2, error("rank lost"));
  p = nextprime(2^62 + random(2^40));
  dd = lift(matdet(Mod(out, p)) / Mod(KN * prod(i = 1, m2, Rt[i,i]), p));
  if(dd != 1 && dd != p - 1, error("determinant check failed"));
  for(t = 1, 3, my(c = if(t == 1, 1, t == 2, m2, random(m2) + 1), y = backsub(Rt[1..m2, 1..m2], out[,c]));
    if(((g[1..m2] * y) % KN) != 0, error("congruence check failed")));
  ln = vector(m2, j, sqrtint(norml2(out[,j])));
  print("stage ", m, " -> ", m2, ": setup ", (t1 - t0)\1000, " s, reduction ", (t2 - t1)\1000, " s, checks ", (getwalltime() - t2)\1000,
        " s; entries at most ", vecmax(apply(x -> #binary(x), concat(Vec(abs(out))))), " bits; log2 length: min ", #binary(vecmin(ln)) - 1,
        ", max ", #binary(vecmax(ln)) - 1, ", first ", #binary(ln[1]) - 1);
  out;
}
staged(sched, tag) = {
  my(GT = Mat(KN * Rt[1,1]), start = 1);
  forstep(i = #sched, 1, -1, my(F = Str(tag, "_", sched[i], ".bin"), ok = 0);
    iferr(GT = read(F); ok = 1, E, ok = 0);
    if(ok, start = i + 1; print("resuming from the checkpoint of dimension ", sched[i]); break));
  for(i = start, #sched, GT = stage(GT, sched[i]); system(Str("rm -f ", tag, "_", sched[i], ".bin")); writebin(Str(tag, "_", sched[i], ".bin"), GT));   \\ writebin appends
  GT;
}
