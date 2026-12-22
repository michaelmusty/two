\\ Optional provenance only. Use dual_basis.bin and coordinates.gp from
\\ the original six-pass comparison in a new working directory.
default(recover,0);
n=257;
Y=read("dual_basis.bin")[1];
T=read("coordinates.gp")[1];
L=Y[n+3..2*n,]~;
Z=T^(-1)*L/2;
if(denominator(Z)!=1 || 2*T*Z!=L,quit(1));
write("quadratic.gp",Z);
print("Wrote 255 quadratic columns");
quit
