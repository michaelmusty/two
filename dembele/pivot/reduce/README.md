# Reducing the degree-257 polynomial

Work of a separate session (20–21 December 2026), in answer to: can the polynomial be simplified, and is
`polredabs` feasible? Nothing here modifies the files of D186–D216; the trace matrices of D196 are read only.
Log times are UTC, so the last runs are stamped 22 December.

Notation: $K=\mathbf Q(\pi)$ with $\pi=\sqrt2$; $f\in\mathbf Z[\pi][X]$ is the monic polynomial of degree 257
of D192 (coefficients up to 102,736 bits), $\theta$ a root, $E=K(\theta)$, and $H=N_{K/\mathbf Q}(f)$ of degree
514 (coefficients up to 205,394 bits). The maximal order of $E$ is $\mathcal O$; $|\operatorname{disc}E|=2^{2913}$.

## Summary

**`polredabs` is not feasible for this polynomial; a reduction of the same kind as `polredbest`, and a stronger
one, are, by a route that avoids powers of $\theta$.** The result is a monic $g\in\mathbf Z[\pi][X]$ of degree 257
with $K[X]/(g)\cong K[T]/(f)$, proved exactly, whose coefficients are up to sixty times shorter:

| Polynomial | Largest coefficient (bits) | Sum of the bit lengths |
|---|---:|---:|
| $f$ over $\mathbf Z[\pi]$ (D192) | 102,736 | 26,569,724 |
| $g$, LLL-reduced basis of $\mathcal O$ ([results/lll](results/lll/)) | 3,478 | 937,547 |
| $g$, block reduction up to block size 40 ([results/bkz40](results/bkz40/)) | 2,008 | 565,881 |
| $g$, block reduction up to block size 60 ([results/bkz60](results/bkz60/)) | 1,722 | 484,050 |
| $H=N(f)$ over $\mathbf Z$, degree 514 (D193) | 205,394 | 53,010,829 |
| $N(g)$, LLL | 6,935 | 1,864,760 |
| $N(g)$, block size 40 | 4,007 | 1,119,950 |
| $N(g)$, block size 60 | 3,439 | 961,548 |

- Each $g$ comes with a polynomial $\Psi$ such that $\Psi/g'$ is a root of $f$ in $K[X]/(g)$. The identity
  $F(\Psi,g')\equiv0\bmod g$ over $\mathbf Z[\pi]$ was computed exactly by two independent programs
  (PARI and Python/GMP) for every row above. The acceptance test of the other session
  (`../height/check.gp`, a third method) passed for all three, and that session's own search reached an
  equation of the same height as the LLL row from the same basis.
- $\operatorname{disc}N(g)$ is $2^{4701}$ (LLL), $2^{3937}$ (block size 40) and $2^{6873}$ (block size 60)
  times an odd square, as it must be for a generator of a field of discriminant $2^{2913}$; $N(g)$ and $H$
  have the same factorization degrees modulo every prime below 400 that divides neither discriminant.
- PARI's own `polredbest` does not get there. It takes polynomials over $\mathbf Q$; the relative command
  `rnfpolredbest(K, f)` passes to $H$ and gave no result in 90 minutes. Started from a reduced $g$ it finds
  an order of discriminant $2^{2913}$ in 13 minutes and then runs out of 16 GB before its lattice reduction
  begins ([below](#why-the-literal-approach-fails)).
- A by-product: each reduced equation gives a short exact proof that no odd prime ramifies in $E$
  ([below](#no-odd-prime-ramifies-an-exact-check-on-a-reduced-equation)).
- The LLL row is the kind of result `polredbest` returns: the characteristic polynomial of an element of an
  LLL-reduced basis of the maximal order. `polredabs` in addition needs all shortest vectors of a lattice of
  dimension 514. By the Gaussian heuristic the shortest generators have conjugates of size about 1.7 (root
  mean square), hence a polynomial $g$ with coefficients of a few hundred bits. Block reduction closes part of
  the gap (conjugates of typical size $2^{14.4}$ after LLL, $2^{8.6}$ after block size 40, $2^{7.6}$ after
  block size 60); the rest is a shortest-vector problem that is out of reach in this dimension.
- The other session's detached searches in `two_remote_magma/paper_reduce` read `dual_basis.bin` and
  `primal.bin` of this work. The better bases `bkz/primal.bin` and `bkz60/primal.bin` on Chatelet have the same
  format. Each `results/*/reduced_map.json` has the keys and layout of that session's proposals (`u`, `v`,
  `psi_u`, `psi_v`) and meets the format conditions of its `verify.py`; the test that `verify.py` runs was
  applied to the same coefficients with `h16_accept.sh`.

## Checking a result

The statement to check involves only $f$, $g$ and $\Psi$. From this directory:

```sh
R=$PWD; W=$(mktemp -d)
(cd ../review && sage -python -B r02_export.py "$W")    # fAB.gp: f = A + pi*B, from theta_d191/polynomial257.json
cp results/bkz60/reduced_poly.gp "$W"
sage -python -B h11_verify_gmp.py "$W"                  # exact proof; ends with "F(Psi, g') mod g = 0: True"
(cd "$W" && gp -q -D parisizemax=6G "$R/h10_summary.gp" < /dev/null)
```

The fourth line is the proof (step 7 below). It needs Python with gmpy2, for which Sage is used, and takes
eight or nine minutes on a laptop. The last line prints the sizes and repeats the cheap tests in 20 seconds: discriminant,
splitting of small primes, and the identity modulo ten primes. `h09_verify.gp` is the same proof in PARI (11 to
20 minutes on Chatelet).

## Why the literal approach fails

`polredbest` and `polredabs` accept polynomials over $\mathbf Q$ only. For the polynomial of degree 257 over
$K$ the command is `rnfpolredbest(K, f)`. It forms the absolute polynomial of degree 514, which here is $H$
itself (the script checks this), and calls `polredbest` on it (PARI 2.17.4, `src/basemath/base1.c`, function
`rnfpolred_i`). `polredbest` has two steps: a basis of $\mathcal O$ written in powers of the root, and the
reduction of the lattice of dimension 514 given by the complex embeddings of that basis.

- $\operatorname{disc}H$ has 105,604,147 bits. It is $2^{74067}m^2$ with $m$ odd of 52,765,040 bits
  (`n05_disc_shape.gp`), so the index of $\mathbf Z[\theta]$ in $\mathcal O$ is $2^{35577}m$. The primes below
  500,000 in $m$ are 71, 1759, 9521 and 32257; the rest has 52,764,995 bits and unknown factorization.
- First step. `polredbest` removes the primes below 500,000 and treats the rest as if it were prime (this is
  seen in the runs on the reduced equations below). For $H$ that means arithmetic modulo a number of 52.8
  million bits in degree 514 and a basis with a denominator of that size. The runs did not get that far: at
  the prime 2 alone the step was still running after four hours.
- Second step. The embeddings of the basis are needed to a precision beyond the size of that denominator, for
  each of the $514^2$ entries of the lattice: more than a terabyte for $H$.
- `polredabs` then enumerates short vectors in dimension 514, which is out of reach in any case.

Measured on Chatelet (`n01_literal_plain.gp`, `n02_literal_two.gp` with the system PARI/GP 2.15.5;
`n03_literal_relative.gp` with PARI/GP 2.17.4, four threads, 16 GB; logs in `results/logs/`):

| Call | Outcome |
|---|---|
| `polredbest(H)` | no result after 3600 s |
| `polredabs(H)` | no result after 3600 s |
| `nfbasis([H,[2]])` (order maximal at 2 only) | no result after 14,400 s; the stack had grown to 8.2 GB |
| `polredbest([H,[2]])` | stopped by hand after about 50 minutes without result |
| `rnfpolredbest(K, f)` | no result after 5400 s: the discriminant took 4,070 s of processor time (about 17 minutes), and the rest was spent in the maximal order at 2, with the stack at 8 GB |

An earlier version of this note said that the odd part of the index is the number $n$ of 407,981 bits. That
was wrong: $n$ belongs to the lattice $\Lambda$ of the next section, and the odd part of the index of
$\mathbf Z[\theta]$ is the number $m$ above, about 130 times longer.

### The same commands on the reduced equations

From a reduced $g$ the first step is quick and the second is not (PARI/GP 2.17.4, 16 GB each;
`n03_literal_relative.gp`, `n04_stage_order.gp`):

| Call | Outcome |
|---|---|
| `nfbasis([N(g), 500000])`, block size 40 (the first step as `polredbest` runs it) | finished in 777 s: an order of discriminant exactly $2^{2913}$, with a basis whose denominator has 1,096,495 bits |
| `rnfpolredbest(K, g)`, block size 60 | stack overflow at 16 GB after 4,791 s, before the lattice reduction began |
| `rnfpolredbest(K, g)`, block size 40 | stack overflow at 16 GB after 8,631 s, before the lattice reduction began |

- For the root $\alpha$ of $N(g)$ (block size 40) the index of $\mathbf Z[\alpha]$ is
  $2^{512}\cdot7\cdot167\cdot569\cdot1117\cdot15101\cdot79901$ times a number of 1,096,433 bits. PARI treats
  that number as a prime, and Dedekind's criterion is enough there. The discriminant $2^{2913}$ of the order
  it finds is the value of D193 and D197, obtained here from $N(g)$ alone, without the trace matrices of
  D196. The part at 2 is PARI's complete algorithm for a prime. The treatment of the unfactored number is
  not a proof, so this is an agreement. The
  [next section](#no-odd-prime-ramifies-an-exact-check-on-a-reduced-equation) turns the odd part into an
  exact check.
- The second step then asks for the embeddings of 514 basis elements to about a million bits each, the size
  of the denominator: more than 30 GB for each of the two matrices PARI builds, about $514^3\approx10^8$
  multiplications of such numbers to fill them, and after that the reduction of a lattice of dimension 514
  whose entries all have a million bits. These sizes are read from the source
  (`make_M_G` and `get_red_G` in `base1.c`); the measurement is the overflow at 16 GB, and PARI's line
  "starting LLL" never appeared. The staged reduction of step 4 below avoids exactly this: there the numbers
  get shorter as the dimension grows.
- Had the command finished, its result would be the characteristic polynomial of an element of an
  LLL-reduced basis, or of a sum or difference of two of them: the kind of equation in the LLL row of the
  summary. `polredbest` keeps its input unless one of these has a smaller discriminant (`polred_aux`,
  `ZX_is_better`).

## No odd prime ramifies: an exact check on a reduced equation

PARI's first step suggests a check that needs no factorization. Let $N=N(g)$ for a reduced $g$ and $\alpha$
a root of $g$. As $g$ is irreducible over $K$ and differs from its conjugate, $N$ is the minimal polynomial
of $\alpha$ over $\mathbf Q$ and $E=\mathbf Q(\alpha)$. Three exact facts are checked:

1. $\operatorname{disc}N=2^eM^2$ with $M$ odd.
2. An integer $r$ satisfies $N(r)\equiv0\pmod M$. Let $U$ be the quotient of $N$ by $X-r$ modulo $M$, monic
   of degree 513 with coefficients in $[0,M)$. Then $N=(X-r)U+MW$ with $W\in\mathbf Z[X]$.
3. An integer $s$ satisfies $U^2\equiv sMU$ modulo $(M^2,N)$.

Put $\gamma=U(\alpha)/M$. By 2, $(\alpha-r)\gamma=-W(\alpha)$. By 3, $\gamma^2-s\gamma\in\mathbf Z[\alpha]$.
So $\mathbf Z[\alpha]+\mathbf Z\gamma$ is a ring. As $U$ is monic of degree 513, $k\gamma\in\mathbf Z[\alpha]$
only if $M$ divides $k$. This ring is therefore an order of $E$ in which $\mathbf Z[\alpha]$ has index $M$,
and its discriminant is $2^e$. Hence the discriminant of $E$ divides $2^e$, and no odd prime ramifies in $E$.

Nothing is assumed about $M$, a number of about a million bits. The integer $r$ is found as PARI finds
it: $N$ has a double root modulo each prime in $M$, and Euclid's algorithm for $N$ and $N'$ modulo the
unfactored part of $M$ runs through without meeting a divisor of zero. The proof does not depend on how
$r$ was found.

| Equation | $e$ | $M$ (bits) | Primes below 500,000 in $M$ | `n06_odd_order.gp` (PARI, Chatelet) | `n07_odd_order_check.py` (Python, `otto`) |
|---|---:|---:|---|---|---|
| LLL | 4701 | 1,844,713 | 17, 105401 | pass, 22 minutes | pass, 7 minutes |
| block size 40 | 3937 | 1,096,493 | 7, 167, 569, 1117, 15101, 79901 | pass, 12 minutes | pass, 3.5 minutes |
| block size 60 | 6873 | 949,541 | 4129 | pass, 10 minutes | pass, 3 minutes |
| ninth pass of `../height` | 2913 | 953,299 | 313 | pass, 10 minutes | pass, 2.5 minutes |

`n06_odd_order.gp` finds $r$ and $s$, checks the three facts and writes $r$ and $s$ to `odd_order.json` next
to each equation (`results/lll`, `results/bkz40`, `results/bkz60`, `results/center60_pass9`).
`n07_odd_order_check.py` checks the same facts from that file without PARI: the discriminant by FLINT, the
rest in Python integers. It rejects a changed $r$ or $s$ on a small example. Logs: `n06.log` and `n07.log`
next to each equation. To repeat the second check from this directory:

```sh
sage -python -B n07_odd_order_check.py results/bkz60
```

This is a second proof of section 3 of [D193](../../certificates/field-d193.md), by another argument.
D193 bounds the common divisor of two reductions by a determinant and then excludes a transposition in
the inertia group. Here one element $\gamma$ of $E$ is shown to be integral. The check uses that $N(g)$
defines $E$, which is step 7 below. By itself it says nothing at 2.

The last row closes that gap. It is the other session's
[ninth-pass equation](../height/centered.md#a-short-discriminant-check-at-2), with generator $\beta$;
`n08_centered_to_gp.py` copies its coefficients into the input format. It defines $E$ by
[that session's field maps](../height/centered.md#field-maps-and-the-three-output-files): an affine change
over $K$ of an equation checked by the identity of step 7. That session proves from the same
coefficients modulo 64 that $\mathbf Z_2[\beta]$ is the maximal order at 2 and that the exponent of 2 in
the discriminant of $E$ is 2913, and notes that the odd primes still rest on D193. Here $e=2913$ for this
equation, so the order $\mathbf Z[\beta]+\mathbf Z\gamma$ with $\gamma=U(\beta)/M$ has discriminant
$2^{2913}$. Together: this order is the ring of integers of $E$, with basis
$1,\beta,\dots,\beta^{512},\gamma$, and the discriminant of $E$ is $2^{2913}$. Both arguments start from
the 515 coefficients of one irreducible polynomial, and neither uses section 3 of D193.

## The route taken

The other session's exact matrices $B=\operatorname{Tr} _{E/K}(l_il_j)$ and
$C=\operatorname{Tr} _{E/K}(\tfrac\theta4 l_il_j)$ (D196, `theta_d196/cache/input.bin`) describe the lattice
$\Lambda=\bigoplus\mathbf Z[\pi] l_i$ with $l=(1,\theta/4,(s/4)^2h_b)$, and $\Lambda$ is very close to
$\mathcal O$:

1. **Odd part** (`m04_exact.gp`, `m05_structure.gp`). Exactly, $N(\det B)=2^{9312}n^2$ with $n$ odd of
   407,981 bits. Since $\operatorname{disc}(\mathcal O/\mathbf Z[\pi])=\pi^{2142}$, the odd part of
   $[\mathcal O:\Lambda]$ is $n$. The coordinates of $\theta^2/16$ on the basis $l$ have a denominator ideal of
   norm exactly $n$ with $\mathbf Z[\pi]/\mathfrak a\cong\mathbf Z/n$. Hence $\Lambda+\mathbf Z[\pi]\theta^2$
   equals $\mathcal O$ at every odd prime, and an element $\xi=\sum y_il_i^*$ of the dual of $\Lambda$
   ($y_i=y_{0,i}+y_{1,i}\pi$) lies in the dual of $\mathcal O$ away from 2 exactly when
   $$\sum_i w_i (y_{0,i}+r y_{1,i})\equiv0\pmod n,\qquad r^2\equiv2 .$$
   One congruence modulo a 407,981-bit number takes the place of the 52.8-million-bit denominator that a
   basis in powers of $\theta$ has. Exact tests:
   `k01_check_congruence.gp`, `k02_check_known_elements.gp`.
2. **The prime 2** (`t01_dyadic_basis.py`, `t02_dyadic_lattice.gp`). The other session's routine
   (`theta/dyadic193.py`, imported read-only) gives a $\mathbf Z_2[\pi]$-basis of $\mathcal O\otimes\mathbf Z_2$
   as polynomials in $\theta$. It is converted to the coordinates of $l$ with the 2-adic matrix $4B^{-1}C$ of
   multiplication by $\theta$. Checks: index $2^{3585}=2^{(9312-2142)/2}$ over $\Lambda$, contains 1, stable
   under $\theta$.
3. **Geometry** (`g01_geometry.gp`). The values of the $l_i$ at the 514 complex roots (600 digits) give the
   quadratic form $T_2$ on the dual lattice; its Cholesky factor is nearly diagonal.
4. **Lattice reduction** (`h04_staged.gp`, `h05_run_staged.gp`, `h15_run_from400.gp`, `h06_two_part.gp`). The
   dual of $\mathcal O$ is reduced with PARI's `qflll` (its implementation of FLATTER, Ryan–Heninger). Reducing
   the 514-dimensional lattice with one 408,913-bit row directly overflowed a 48 GB stack (`h01_lll_odd.gp`).
   Instead the coordinates are added in stages: the lattice restricted to the first $m$ coordinates has index
   $n$ for every $m$, so the numbers have about $408{,}000/m$ bits and are small by the time the dimension is
   large. Every stage checks the determinant modulo a prime and pulls three vectors back exactly. The
   conditions at 2 are then imposed as a sublattice of index $2^{4613}$ and the result reduced again.
   Measured: the stages from dimension 2 to 400 (unmodified PARI; the last three took 785, 1,770 and
   5,126 s) and one final stage 400 → 514 (patched build, 8,365 s, 8 GB). The entries fall from 204,720 bits in
   dimension 2 to 930 bits in dimension 514. The sublattice at 2 has index $2^{4613}$ as predicted, and its
   reduction took 1,642 s. The reduced basis of the dual of $\mathcal O$ has vectors of length $2^{14.8}$ to
   $2^{15.5}$ (length means $\sqrt{T_2}$ throughout).
5. **Short elements of $\mathcal O$** (`h07_primal.gp`, `h07b_table.gp`). The basis dual to the reduced dual
   basis is a basis of $\mathcal O$. Taken in reverse order it is already nearly reduced; it is reduced once
   more (905 s). The script requires the covolume $2^{1456.5}$ of the maximal order and that 1, $\pi$ and
   $\theta$ have integral coordinates with the right complex embeddings (they agree to 594 digits). The basis
   vectors have length $2^{18.5}$ to $2^{19.3}$; the element 1 has length $\sqrt{514}=2^{4.5}$. `h07b_table.gp`
   lists the sizes of the numerical characteristic polynomials: 3,478 to 3,718 bits for the 514 basis elements.
6. **Exact polynomial** (`x01_modp.gp`, `h08_exact.gp`). For the chosen element $\alpha$ the characteristic
   polynomial $g$ over $K$ and the polynomial $\Psi$ with $\Psi(\alpha)=\theta g'(\alpha)$ are computed
   modulo 62-bit primes from $B$, $C$, $f$ and the exact lattice basis, and combined by the Chinese remainder
   theorem (69 primes, 76 s for the LLL element). Stability under four extra primes is required, and agreement
   with the values computed from the complex embeddings to a relative $2^{-256}$ of the size of the terms
   (observed: $2^{-1946}$). The coefficients exceed the working precision, so nothing is rounded.
7. **Proof of isomorphism** (`h09_verify.gp`, `h11_verify_gmp.py`). With $F$ the homogenization of $f$,
   $$F(\Psi,g')=\sum_k f_k\Psi^k (g')^{257-k}=0\quad\text{in }\mathbf Z[\pi][X]/(g)$$
   is computed exactly. As $\gcd(g,g')=1$, $t=\Psi/g'$ is a root of $f$ in $K[X]/(g)$, so
   $K[T]/(f)\to K[X]/(g)$, $T\mapsto t$, is an injective homomorphism between $K$-algebras of dimension 257,
   hence an isomorphism. This statement uses only $f$, $g$ and $\Psi$; none of the steps 1–6 has to be trusted.
   The sum is evaluated by halving the range of $k$, so that numbers of a million bits occur in a few products
   only. `h09_verify.gp` (PARI, reduction with a table of $X^k\bmod g$) and `h11_verify_gmp.py` (Python
   integers, products by packing into one integer, reduction by synthetic division) are independent
   implementations. On random data of the full size they take 46 and 27 minutes on Chatelet and both answer
   "not zero", as they must. On the results they answer zero: 1,192 s and 793 s for the LLL element, 781 s and
   502 s for block size 40, 647 s and 433 s for block size 60. The Python proof was repeated on `otto` for block sizes 40 and 60 (516 s and 442 s). `h16_accept.sh` runs the other session's `check.gp` on a result: the same identity
   modulo enough 61-bit primes that their product exceeds a bound for the remainder (23,296 primes and 37
   minutes for the LLL element, 16,824 primes and 26 minutes for block size 40, 14,667 primes and 22 minutes
   for block size 60; logs `accept_check.log`). `h10_summary.gp` repeats the identity modulo ten primes in a few seconds.
8. **Stronger reduction** (`h14a_export.gp`, `h14_bkz_windows.py`, `h14b_import.gp`, `h14_chain.sh`,
   `h14c_chain.sh`). The reduced basis of $\mathcal O$ is improved by block reduction (BKZ, fplll). fplll's floating-point
   routines cannot treat dimension 514 at once, so the basis is cut into windows of 100 to 120 consecutive
   vectors: the lattice of a window, projected orthogonally to the earlier vectors, is read off a
   multiprecision Gram–Schmidt computation of the whole basis, reduced in double precision, and the unimodular
   transformation found is applied exactly to the big basis. Tilings alternate between two offsets. The
   accumulated transformation $U$ is exact; the import requires $\det U=\pm1$ and an unchanged covolume, and
   steps 6 and 7 are then repeated for the new element. Block sizes 20 (45 sweeps), 30 (15) and 40 (8) took
   38, 13 and 9 minutes and brought the root Hermite factor from 1.0220 to 1.0150, 1.0139 and 1.0134; the basis
   vectors now have length $2^{12.7}$ to $2^{13.4}$. Block sizes 50 (16 sweeps, 22 minutes) and 60 (8 sweeps, 61
   minutes) followed (`h14c_chain.sh`, directory `bkz60`): root Hermite factors 1.0126 and 1.0120, basis vectors
   of length $2^{11.7}$ to $2^{12.4}$. The last sweeps of block size 60 still gained a little. As an estimate
   from these runs, each further increase of the block size by 10 saves about 5% of the coefficient length and
   costs about ten times the time of the previous one.

`toy_run.sh WORKDIR` runs steps 3–7 on a degree-5 example of the same shape (a few seconds); it recovers the
small polynomial the example was built from. The example cannot show failures that depend on size. Two were
found at full size and repaired: the comparison with numerical values in step 6 (now relative), and a table in
step 5 that rounded numbers larger than the working precision (now `h07b_table.gp`, sizes only).

Two notes on the runs. Windows wider than about 160 vectors fail inside fplll ("infinite loop in babai"), in
double and in long double precision (240 locally, 257 on Chatelet), so the windows stay at 100 to 120. The
other session's searches wait for `dual_basis.bin` and `primal.bin` and stop when a file `chain.rc` in
`reduce_poly` is not empty. The first chain here was started under the job name `chain`, so its exit status
1 landed in that file and stopped both searches at 00:18 UTC on 21 December. The file was renamed at 02:05 UTC
(note in `chain.log`); the later chains write `chain.rc` only when a step fails.

## A memory problem in PARI's `qflll`, and its cause

With the unmodified PARI/GP 2.17.4 the stack of the staged reduction doubled again and again (to 64 GB in
dimension 450) although the live data are a few gigabytes. One job ended with a stack overflow at its 64 GB
limit; another was terminated from outside (exit code 143) at a moment when these jobs together used about
110 GB of the machine's 125 GB.

The cause is the macro `gc_needed` (`src/headers/paristio.h`). A routine collects garbage only if its reference
point lies in the upper half of the current stack:

```c
#define gc_needed(av,n) (avma < (pari_sp)stack_lim(av,n) && (av) > ((pari_mainstack->bot >> 1) + (pari_mainstack->top >> 1)))
```

In the recursive FLATTER the callers hold up to half the stack when an inner routine starts (a floating-point
LLL on a block of dimension 56, or the QR factorization at the top level). That routine then never collects,
runs into the end of the stack, and PARI doubles the stack. This was found with a backtrace printed from
`paristack_resize` in a separate diagnostic build (`d03_patch_lll.py`, `d06_patch_init.py`, `d04_build_dbg.sh`,
`d07_resolve_bt.sh`).

`d09_patch_gc.py` removes the second condition; `d09_build_gc.sh` builds this copy as `sw/pari-gc-inst`. With
it and a fixed 8 GB stack (`gprc_gc`) the stage 257 → 300 gives the same matrix as the unmodified build, bit
for bit, in the same time, with 7.6 GB of memory (`d10_gc_test.gp`), and the final stage 400 → 514, the second reduction at 2 and the primal
reduction all ran in 8 GB. The unmodified build `sw/pari-inst` is untouched.

Two smaller points. `gp` continues with the next line of a script after an error, so a failed reduction was
followed by a `writebin` of an unassigned variable and "finished"; the checks of the next script caught it.
`recover = 0` in the GPRC makes any error end `gp` with exit code 1. The stage time of `qflll` depends on the
dimension and hardly on the number of new vectors, so one jump (400 → 514) is better than several stages.

## Files

| File | Role |
|---|---|
| `chat.py` | helper for the Chatelet directory `two_remote_magma/reduce_poly` (put, get, sh, bg) |
| `n01_literal_plain.gp`, `n02_literal_two.gp` | literal `polredbest`/`polredabs`/`nfbasis` attempts on $H$ |
| `n03_literal_relative.gp` | `rnfpolredbest` over $K$ on $f$ or on a reduced $g$, with PARI's trace of the stages |
| `n04_stage_order.gp`, `n05_disc_shape.gp` | the maximal-order step alone on $N(g)$; the power of 2 and the odd part of $\operatorname{disc}H$ |
| `n06_odd_order.gp`, `n07_odd_order_check.py` | exact check that no odd prime ramifies, from a reduced equation; two implementations |
| `n08_centered_to_gp.py` | input for that check from a `centered.json` of `../height` |
| `m02_export.py` | exports $B$, $C$ from `theta_d196/cache/input.bin` to `BC.gp` |
| `m03_eig.gp` | local exploration at 1500 digits (roots, values of the basis functions); its last test did not run |
| `m04_exact.gp`, `m05_structure.gp` | exact $\det B$, adjugate columns, structure of the odd quotient, `knap1.gp` |
| `k01_check_congruence.gp`, `k02_check_known_elements.gp` | exact tests of the congruence |
| `t01_dyadic_basis.py`, `t02_dyadic_lattice.gp` | the maximal order at 2 in the coordinates of $l$ |
| `g01_geometry.gp` | embeddings and Cholesky factor, `geom.bin` |
| `c01_lll_calibrate.gp` | timing of `qflll` on synthetic lattices of dimension 514 |
| `h01_lll_odd.gp` | direct reduction (failed: stack overflow at 48 GB) |
| `h03_staged.gp` | first staged version (superseded by `h04_staged.gp`) |
| `h04_staged.gp`, `h05_run_staged.gp` + `h05_sched.gp` | staged reduction of the odd part, dimensions 2 to 400 (unmodified PARI) |
| `h05b_run_from257.gp`, `h05c_run_from350.gp` (+ `_sched.gp`) | other schedules, stopped or failed (see above) |
| `h15_run_from400.gp` + `h15_sched.gp`, `gprc_gc` | final stage 400 → 514 with the patched build |
| `h06_two_part.gp` | conditions at 2 and second reduction, `dual_basis.bin` |
| `h07_primal.gp`, `h07b_table.gp` | reduced basis of $\mathcal O$ (`primal.bin`) and table of candidates |
| `x01_modp.gp`, `h08_exact.gp` | exact $g$ and $\Psi$, `reduced_poly.gp` |
| `h09_verify.gp`, `h11_verify_gmp.py` | exact verification, two implementations |
| `h10_summary.gp` | sizes, discriminant, splitting and quick modular checks, JSON export |
| `h12_chain.sh`, `h13_chain.sh`, `h13b_chain.sh` | run steps h06–h11 on Chatelet after the reduction (h12: first version; h13b: from the table on) |
| `h14a_export.gp`, `h14_bkz_windows.py`, `h14b_import.gp`, `h14_chain.sh`, `h14c_chain.sh` | stronger reduction of the basis of $\mathcal O$, and the chains that run it |
| `h16_accept.sh`, `h16_candidate.gp` | the acceptance test of `../height` applied to a result |
| `d02_debug_stage.gp`, `d05_l2_only.gp` (+ `_param.gp`) | one stage with debug output; floating-point LLL alone |
| `d03_patch_lll.py`, `d06_patch_init.py`, `d04_build_dbg.sh`, `d07_resolve_bt.sh` | diagnostic build of PARI (memory probes, backtrace on stack growth) |
| `d09_patch_gc.py`, `d09_build_gc.sh`, `d10_gc_test.gp` | the patched build and its test |
| `d11_fake_full.gp` | random data of full size, for timing the two verification scripts |
| `d12_synthetic_lattice.gp` | synthetic reduced lattice of dimension 514, for testing `h14_bkz_windows.py` |
| `d13_twopart_pretest.gp` | the 2-adic step at full size on an unreduced basis (index $2^{4613}$ confirmed) |
| `toy_gen.gp`, `toy_run.sh` | end-to-end test on a degree-5 example |
| `results/` | `lll/`, `bkz40/`, `bkz60/`: for each element `reduced_poly.gp` ($g$ and $\Psi$ for PARI; `RJ`, `RT` identify the element), `reduced_poly.json` ($g$), `reduced_norm_poly.json` (the norm of $g$), `reduced_map.json` ($g$ and $\Psi$), `summary.txt` and the logs of steps 6 and 7 (`accept_check.log`: the acceptance test of `../height`); `SHA256SUMS`: checksums of the equation files; `logs/`: logs of the other steps and of the literal attempts |

The large intermediate files (`knap1.gp`, `geom.bin`, checkpoints, `dual_basis.bin`, `primal.bin`) stay on
Chatelet in `two_remote_magma/reduce_poly`; they are not needed to check the result. `fAB.gp` ($f=A+\pi B$,
8 MB) is written by `../review/r02_export.py`.

## Software

PARI/GP 2.17.4 built from the official source in `two_remote_magma/reduce_poly/sw` on Chatelet (the system
`gp` there is 2.15.5, without FLATTER): `sw/pari-inst` unmodified, `sw/pari-gc-inst` with the one-line change
above. Sage 10.3 on Chatelet (fpylll 0.6.0, fplll 5.4.5, gmpy2) for `h14_bkz_windows.py` and
`h11_verify_gmp.py`; PARI/GP 2.17.1 and Sage 10.6 on `otto`.
