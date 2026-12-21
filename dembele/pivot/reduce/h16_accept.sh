#!/bin/sh
# Chatelet: a third, independent proof of the change of generator, with the acceptance test of the other session
# (../paper_reduce/check.gp, read only; see dembele/pivot/height/README.md): f(Psi/g') = 0 in K[X]/(g) modulo
# enough 61-bit primes that their product exceeds a bound for the integer coefficients of the remainder.
# Usage (in two_remote_magma/reduce_poly): sh h16_accept.sh DIR     (DIR contains reduced_poly.gp; log DIR/accept/check.log)
D=${1:?directory with reduced_poly.gp}
R=$PWD
CHECK=${CHECK:-$R/../paper_reduce/check.gp}
GP=${GP:-$R/sw/pari-inst/bin/gp}
mkdir -p "$D/accept" && cd "$D/accept" || exit 1
ln -sf "$R/fAB.gp" fAB.gp
"$GP" -q -D recover=0 -D parisizemax=4G "$R/h16_candidate.gp" < /dev/null > candidate.log 2>&1
[ -s candidate.gp ] || { echo "no candidate.gp"; exit 1; }
"$GP" -q -D recover=0 -D parisizemax=4G -D nbthreads=1 "$CHECK" < /dev/null > check.log 2>&1 || { echo "check.gp ended with an error"; exit 1; }
grep -q '^CERTIFIED' check.log || { echo "no certificate"; exit 1; }
grep -v Warning check.log | tail -2
