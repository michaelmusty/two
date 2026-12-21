\\ T2 geometry of the lattice dual to Lambda = Z[pi]<l_0..l_256>, l = (1, theta/4, (s/4)^2 h_b).
\\ For xi = sum_i y_i l_i^* (l^* the trace-dual basis, y_i = y0_i + y1_i*pi) the 514 real coordinates of xi under the
\\ embeddings are AA * (y0; y1).  Writes geom.bin = [AA, R] with AA = Q*R (R upper triangular) and prints the profile of R.
\\ Usage: GPRC=gprc_big gp -q g01_geometry.gp < /dev/null      (reads fAB.gp, BC.gp)
default(realprecision, 600);
read("fAB.gp"); read("BC.gp");
n = 257; s = 2^31*3^24*(7*701*2459*14423*1783867*5620469)^4; sg = s/4;
deg = vector(n, i, if(i==1, 0, if(i==2, 1, 2)));
idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
PREC = 600;
\\ real 257 x 257 matrix A with A^T A = sum over the 257 roots of conj(l)^T l  (rows: real roots, then sqrt2*Re, sqrt2*Im of one root per conjugate pair)
doemb(e) = {
  my(r2, P, dP, Bm, Cm, rt0, rts, reps, res, nn = n, pp = PREC, rows = List(), sc);
  localprec(60); r2 = e*sqrt(2);
  P = sum(i = 0, n, (A[i+1] + r2*B[i+1]) / s^(n-i) * 'x^i); rt0 = polroots(P);
  localprec(PREC); r2 = e*sqrt(2);
  P = sum(i = 0, n, (A[i+1] + r2*B[i+1]) / s^(n-i) * 'x^i); dP = P';
  rts = vector(#rt0, i, my(z = bitprecision(rt0[i], getlocalbitprec())); if(abs(imag(z)) < 1e-30, z = real(z)); for(k = 1, 6, z -= subst(P,'x,z)/subst(dP,'x,z)); z);
  reps = select(z -> imag(z) >= 0, rts);
  print("embedding ", e, ": ", #reps, " representatives, max |P/P'| at the roots = ", precision(vecmax(apply(z->abs(subst(P,'x,z)/subst(dP,'x,z)), reps)), 19));
  Bm = matrix(n, n, i, j, (Bx[idx(i,j)] + r2*By[idx(i,j)]) / sg^(deg[i]+deg[j]));
  Cm = matrix(n, n, i, j, (Cx[idx(i,j)] + r2*Cy[idx(i,j)]) / sg^(deg[i]+deg[j]+1));
  res = parapply(t -> localprec(pp); my(M = Cm - t*Bm, v, w); v = concat(matsolve(M[1..nn-1, 1..nn-1], -M[1..nn-1, nn]), [1]~); w = Bm*v;
                      [w/w[1], abs(v~*w/w[1]^2 - 1)], reps);
  print("   max |v^t B v/(Bv)_1^2 - 1| = ", precision(vecmax(vector(#res, k, res[k][2])), 19));
  sc = vector(n, i, sg^deg[i]);
  for(k = 1, #reps, my(l = vector(n, i, sc[i]*res[k][1][i]));
    if(imag(reps[k]) == 0, listput(rows, real(l)), listput(rows, sqrt(2)*real(l)); listput(rows, sqrt(2)*imag(l))));
  [reps, matconcat(Vec(rows)~)];
}
t0 = getwalltime();
E1 = doemb(1); print("   wall ", (getwalltime()-t0)\1000, " s");
E2 = doemb(-1); print("   wall ", (getwalltime()-t0)\1000, " s");
{
  my(A1 = E1[2], A2 = E2[2], D1, D2, r2 = sqrt(2), AA, QR, R, d, Bchk);
  \\ check: A^T A (complex-bilinear version) reproduces the trace form?  Use instead sum of squares of l_1 = theta/4 against B[2,2]
  D1 = (A1~)^(-1); D2 = (A2~)^(-1);       \\ dual embedding matrices: columns = l_i^*
  print("   inverses done, wall ", (getwalltime()-t0)\1000, " s");
  AA = matconcat([D1, r2*D1; D2, -r2*D2]);
  QR = matqr(AA, 1); R = QR[2];
  d = vector(2*n, i, abs(R[i,i]));
  print("profile of R (log2 |R_ii|): first ", vector(6, i, round(log(d[i])/log(2))), ", last ", vector(4, i, round(log(d[2*n-4+i])/log(2))));
  print("   min ", precision(log(vecmin(d))/log(2), 19), ", max ", precision(log(vecmax(d))/log(2), 19), ", sum ", precision(vecsum(apply(x->log(x)/log(2), d)), 19));
  print("   max |R^T R - AA^T AA| / max = ", precision(vecmax(abs(R~*R - AA~*AA)) / vecmax(abs(AA~*AA)), 19));
  writebin("geom.bin", [AA, R, E1[1], E2[1]]);
  print("   wall ", (getwalltime()-t0)\1000, " s");
}
quit
