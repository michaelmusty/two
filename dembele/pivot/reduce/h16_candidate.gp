\\ Writes candidate.gp (U, V = g; C, D = Psi; constant terms first) for ../height/check.gp from ../reduced_poly.gp.
\\ Usage: in DIR/accept, gp -q h16_candidate.gp < /dev/null       (called by h16_accept.sh)
read("../reduced_poly.gp");
system("rm -f candidate.gp");
write("candidate.gp", "U=", gU, ";\nV=", gV, ";\nC=", psiU, ";\nD=", psiV, ";");
quit
