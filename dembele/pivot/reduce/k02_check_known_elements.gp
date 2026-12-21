\\ Second exact test of knap1.gp.  Every element x of O_max lies in the dual lattice (traces of integers are integers),
\\ and its coordinates on the dual basis l^* are y_i = Tr(x l_i).  For x = l_j these are the columns of B, for x = (theta/4) l_j
\\ the columns of C.  All of them must satisfy the congruence (the 2-part plays no role: the modulus is odd).
\\ Usage: gp -q k02_check_known_elements.gp < /dev/null      (reads BC.gp, knap1.gp)
read("BC.gp"); read("knap1.gp");
n = 257; idx(i,j) = if(i>j, idx(j,i), (i-1)*n - (i-1)*(i-2)/2 + (j-i) + 1);
ok(X, Y, j) = sum(i = 1, n, KW[i]*(X[idx(i,j)] + KR*Y[idx(i,j)])) % KN == 0;
print("columns of B satisfying the congruence: ", sum(j = 1, n, ok(Bx, By, j)), " of ", n);
print("columns of C satisfying the congruence: ", sum(j = 1, n, ok(Cx, Cy, j)), " of ", n);
\\ negative control: a column of B with one entry changed by 1
{ my(X = Bx); X[idx(5,7)] += 1; print("after changing one entry of B: column 7 satisfies it: ", ok(X, By, 7)); }
quit
