\\ Values of the 257 basis functions l_i = (1, theta/4, (s/4)^2 h_b) at the 257 roots, for both real embeddings of sqrt2.
\\ For each root t of P (theta = s*t) the vector m(t) = B v / (B v)_1 with (C - t B) v = 0 in the unscaled basis.
\\ Checks: v^t B v = ((B v)_1)^2 (so that component 1 is the constant function 1), sum over roots of m m^t = B,
\\ and integrality of the power sums of l_i of degree 3, 4, 5.
\\ Usage: gp -q -D parisizemax=3G -D threadsizemax=900M -D nbthreads=6 m03_eig.gp < /dev/null
\\ (reads SCR/fAB.gp, SCR/BC.gp; writes SCR/mvec.bin; stack sizes must be set on the command line)
SCR = "./";
read(concat(SCR, "fAB.gp")); read(concat(SCR, "BC.gp"));
n = 257; s = 2^31*3^24*(7*701*2459*14423*1783867*5620469)^4; sg = s/4;
deg = vector(n, i, if(i==1, 0, if(i==2, 1, 2)));
idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
PREC = 1500;
doemb(e) = {
  my(r2, P, Bm, Cm, rt0, rts, reps, res, G, err1, err2);
  localprec(60); r2 = e*sqrt(2);
  P = sum(i = 0, n, (A[i+1] + r2*B[i+1]) / s^(n-i) * 'x^i);
  rt0 = polroots(P);
  localprec(PREC); r2 = e*sqrt(2);
  P = sum(i = 0, n, (A[i+1] + r2*B[i+1]) / s^(n-i) * 'x^i); my(dP = P');
  rts = vector(#rt0, i, my(z = bitprecision(rt0[i], getlocalbitprec())); if(abs(imag(z)) < 1e-30, z = real(z)); for(k = 1, 7, z -= subst(P,'x,z)/subst(dP,'x,z)); z);
  reps = select(z -> imag(z) >= 0, rts);
  print("embedding ", e, ": ", #reps, " representatives, precision ", precision(real(reps[2])), " digits, max |P(root)/P'(root)| = ", precision(vecmax(apply(z->abs(subst(P,'x,z)/subst(dP,'x,z)), reps)), 19));
  Bm = matrix(n, n, i, j, (Bx[idx(i,j)] + r2*By[idx(i,j)]) / sg^(deg[i]+deg[j]));
  Cm = matrix(n, n, i, j, (Cx[idx(i,j)] + r2*Cy[idx(i,j)]) / sg^(deg[i]+deg[j]+1));
  my(nn = n, pp = PREC);
  res = parapply(t -> localprec(pp); my(M = Cm - t*Bm, v, w); v = concat(matsolve(M[1..nn-1, 1..nn-1], -M[1..nn-1, nn]), [1]~); w = Bm*v;
                      [w/w[1], abs((M[nn,]*v)) / vecmax(abs(M[nn,])) / vecmax(abs(v)), abs(v~*w/w[1]^2 - 1)], reps);
  err1 = vecmax(vector(#res, k, res[k][2])); err2 = vecmax(vector(#res, k, res[k][3]));
  print("   max relative residual of the dropped equation: ", precision(err1, 19), ";  max |v^t B v/(Bv)_1^2 - 1| = ", precision(err2, 19));
  \\ Gram check: sum over all roots (conjugate pairs counted twice via real part)
  G = matrix(n, n);
  for(k = 1, #reps, my(m = res[k][1], c = if(imag(reps[k]) == 0, 1, 2)); G += c*real(m*m~*0 + m*mattranspose(m)));
  print("   max |sum_L m m^t - B| / max|B| = ", precision(vecmax(abs(G - Bm))/vecmax(abs(Bm)), 19));
  [reps, vector(#res, k, res[k][1])];
}
{
t0 = getwalltime();
E1 = doemb(1); print("   wall ", (getwalltime()-t0)\1000, " s");
E2 = doemb(-1); print("   wall ", (getwalltime()-t0)\1000, " s");
writebin(concat(SCR, "mvec.bin"), [E1, E2]);
\\ power sums of l_i = sg^deg * m_i
localprec(PREC);
psum(E, i, k) = my(reps = E[1], mv = E[2], sc = sg^deg[i]); sum(j = 1, #reps, my(z = (sc*mv[j][i])^k); if(imag(reps[j]) == 0, real(z), 2*real(z)));
for(k = 3, 5,
  worst = 0; worst2 = 0; den = 0;
  for(i = 2, n,
    my(p1 = psum(E1, i, k), p2 = psum(E2, i, k), x = (p1+p2)/2, y = (p1-p2)/(2*sqrt(2)), fx, fy, j);
    \\ distance to Z, and smallest j with 2^j*x, 2^j*y near integers
    fx = abs(x - round(x)); fy = abs(y - round(y)); worst = max(worst, max(fx, fy));
    j = 0; while(j < 4000 && max(abs(2^j*x - round(2^j*x)), abs(2^j*y - round(2^j*y))) > 1e-30, j++);
    den = max(den, j); worst2 = max(worst2, max(abs(2^j*x - round(2^j*x)), abs(2^j*y - round(2^j*y))));
  );
  print("power sums of degree ", k, ": max distance to Z = ", precision(worst, 19), "; after clearing 2^j with j <= ", den, ": ", precision(worst2, 19));
);
}
quit
