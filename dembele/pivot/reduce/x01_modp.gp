\\ Arithmetic of E = K[theta]/(f) modulo a prime p with a chosen square root r of 2, in the coordinates of the basis
\\ l = (1, theta/4, (s/4)^2 h_b).  Needs the globals n, idx, Bx, By, Cx, Cy (BC.gp) and A, B (fAB.gp, f = A + pi*B).
\\   modp_setup(p, r)   -> [X^-1, f mod p]: X = coordinates of theta^k (k = 0..256), obtained from F = 4 B^-1 C;
\\                         checks f(theta) = 0 in these coordinates
\\   modp_elt(S, c)     -> the element with l-coordinates c (column over F_p) as a polynomial in theta
\\   modp_gpsi(S, a)    -> [g, psi]: g = characteristic polynomial over K of alpha = a(theta) (mod p), and
\\                         psi with psi(alpha) = theta * g'(alpha);  checks g(alpha) = 0 and the relation
modp_setup(p, r) = {
  my(Bp, Cp, F, Xp, x, fp, chk);
  Bp = matrix(n, n, i, j, Mod(Bx[idx(i,j)] + r*By[idx(i,j)], p));
  Cp = matrix(n, n, i, j, Mod(Cx[idx(i,j)] + r*Cy[idx(i,j)], p));
  F = 4 * matsolve(Bp, Cp);
  Xp = matrix(n, n); x = vectorv(n, i, Mod(i == 1, p));
  for(k = 1, n, Xp[,k] = x; x = F*x);
  fp = Polrev(vector(n+1, i, Mod(A[i] + r*B[i], p)), 'T);
  chk = x + Xp * vectorv(n, k, polcoef(fp, k-1));
  if(chk != 0, error("f(theta) is not 0 in the l-coordinates"));
  [Xp^(-1), fp];
}
modp_elt(S, c) = Polrev(S[1] * c, 'T);
modp_gpsi(S, apol) = {
  my(fp = S[2], p = polcoef(fp, n).mod, z = Mod(apol, fp), P = matrix(n, n), zz = Mod(Mod(1, p), fp), gv, bv, g, b, psi);
  for(k = 1, n, P[,k] = Vecrev(lift(zz), n)~ * Mod(1, p); zz *= z);
  gv = matsolve(P, Vecrev(lift(zz), n)~ * Mod(1, p));
  g = 'X^n - Polrev(gv, 'X);
  bv = matsolve(P, vectorv(n, i, Mod(i == 2, p)));
  b = Polrev(bv, 'X);
  if(subst(g, 'X, z) != 0 || subst(b, 'X, z) != Mod('T, fp), error("self-check failed"));
  psi = (b * deriv(g)) % g;
  [g, psi];
}
