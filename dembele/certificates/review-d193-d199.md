# Independent review of the degree-514 polynomial (D193–D199)

20 December 2026. Written in a separate session from the one that produced
D186–D203. Nothing below reuses that session's code except where stated.
My scripts are in [pivot/review](../pivot/review). They read the saved
polynomial and proof data and nothing else from the earlier work.

## Verdict

The claims about the explicit polynomial hold up.

1. **Nonsolvable and ramified only at 2: confirmed independently.**
   I recomputed the discriminant and the first subresultant with a
   different formula, different software and different primes, and
   obtained the same integers.
2. **Root field discriminant $2^{2913}$: confirmed independently** by a
   different method (Newton polygon of a characteristic polynomial).
3. **Galois group $\mathrm{SL}_2(\mathbf F_{256})^2\rtimes C_8$:
   confirmed.** The argument is sound. The cubic identity it rests on
   passes my own implementation at fresh random primes. The complete
   set of 815 packets passes again when re-run here with my build of
   the released worker, after I read that worker line by line.
4. **$\operatorname{rd}(L)=2^{1518251/262144}$: confirmed** by a second
   calculation from the ramification filtration, given item 3.
5. **Identification with Dembélé's field is open**, as the notes say.
   The evidence is strong. I re-derived 19 of the 44 trace comparisons
   with my own code and all 22 pairs of Frobenius orders.

I found no error. Section 4 lists small remarks. The drafts D200–D203
are outside this review.

## 1. What was checked and how

Notation as in [D193](field-d193.md): $K=\mathbf Q(\pi)$, $\pi=\sqrt2$,
$f=A+\pi B$ monic of degree 257 over $\mathbf Z[\pi]$, $H=A^2-2B^2$.

| Claim | Source | Check made here | Kind |
| --- | --- | --- | --- |
| Saved files are the stated ones | D191, D193 | SHA-256 of both polynomial files and of the proof input | direct |
| $f$ integral, monic; $H=N(f)$ equals the saved polynomial; coefficient weights $\le2^{407i}$ | D193 §1 | [r01](../pivot/review/r01_polys.py), rebuilt from the degree-257 file | independent |
| Factor degrees at $(31,23)$, $(31,8)$, $(97,14)$, $(97,83)$, $(673,283)$, $(673,390)$ and over $\mathbf F_9$ | D193 §1 | r01, Sage and PARI | independent |
| $D=\operatorname{disc}f$ and first subresultant $J$ | D193 §2 | [r03](../pivot/review/r03_worker.gp), [r07](../pivot/review/r07_crt.py): PARI resultant, and $J$ as $D$ times the coefficient of $X^{256}$ in $f'^{-1}\bmod f$, at 439,349 primes below $2^{63}$, CRT; [r04](../pivot/review/r04_direct_det.gp): both Sylvester determinants directly at five primes | independent |
| $D$ is a square in $K$; $\gcd(\lvert N D\rvert,\lvert N J\rvert)=2^{44847}$ | D193 §2–3 | r07, exact integers | independent |
| Jones, Theorem 1.2(3) | D193 §4 | read in the source (arXiv:1209.5169v1, p. 1–2) | read |
| Order 20 at 3; ray class quotient of order 4 | D193 §4 | r01; [r09](../pivot/review/r09_small.gp) with PARI `bnrinit` | independent |
| Cubic identity (1) of D196 | D196 | [r05](../pivot/review/r05_reduce.py), [r06](../pivot/review/r06_cubic.gp): own parser, own construction of $G$, test on all pairs of roots in extension fields | independent, at 21 places |
| Height bound $2^{3129216}$, prime list, receipts | D196 §3–4 | [r10](../pivot/review/r10_bound.py) from my own parse; PARI primality for all 52,160 primes | independent |
| All 815 packets | D196 §4 | worker read line by line, rebuilt against Sage's FLINT, corrupted inputs rejected, **all 815 packets re-run locally** | reproduced |
| Newton polygon of $f$ at $\pi$; one root in $K_2$ | D193 §5 | r09, r11 | independent |
| Degree-256 factor totally ramified; relative exponent 2142; $2^{2913}$; ramification polygon | D193 §5 | [r11](../pivot/review/r11_dyadic.py): characteristic polynomial of one element by power sums, 23,000 bits | independent |
| Upper breaks $3,\tfrac{11}2,\tfrac{27}4,\tfrac{31}4$; last break $\tfrac{39}8$ over $\mathbf Q_2$; $\operatorname{rd}(L)<2^{47/8}$ | D193 §6 | by hand from my ramification polygon | independent |
| Exactly two real roots of $H$ | D197 §1 | PARI `polsturm` (r09) | independent |
| $\operatorname{rd}(L)=2^{1518251/262144}$ | D197 §2–3 | argument read; value recomputed from $\int(1-1/\lvert G^v\rvert)\,dv$ | independent, given the group |
| Frobenius orders at 22 primes agree with the Hecke survey | D194, D198 | [r12](../pivot/review/r12_orders.gp) | independent |
| Trace polynomials at 44 places | D198 | [r13](../pivot/review/r13_traces.py) at the 19 places with $p\equiv1\bmod3$, $p>7$ and $B$ invertible | independent, partial |
| Two global alternatives; local inclusion | D199 | read; the quoted statements of Dembélé and Serre checked in the paper | read |

## 2. Details

### Ramification away from 2

The earlier session used FLINT determinants with two disjoint prime
sets. I used PARI's resultant and the identity $J=D\cdot c_{256}$,
where $c_{256}$ is the coefficient of $X^{256}$ in the inverse of $f'$
modulo $f$, at every prime $p\equiv\pm1\bmod 8$
in a window below $2^{63}$ (439,349 primes, both square roots of 2,
none skipped). The CRT modulus has 27,678,987 bits and the bound
needs 26,786,580. The four coordinates have 26,361,916, 26,361,915,
26,157,239 and 26,157,238 bits. Their hashes equal the recorded ones.
$N(D)>0$ is a perfect square and $D=(u+v\pi)^2$ with integers $u,v$
whose hashes also agree. $v_2(N D)=45184$, $v_2(N J)=44847$ and
the gcd of the two norms is exactly $2^{44847}$.

With the reductions at $(31,23)$ and $(673,283)$ this proves, with no
other input, that the splitting field is nonsolvable and unramified
at every odd prime. The argument in D193 §§1–3 is correct, including
at $p=257$, where it matters that $f$ is monic.

### The group

Jones's theorem says what D193 uses. The 255-cycle is the Frobenius
at $(31,8)$. The order-20 element at 3 forces $4\mid|G/S|$. In PARI
the ray class group of $K$ modulo $32\infty_1\infty_2$ is
$C_8\times C_2\times C_2$. Its quotient by the classes of the primes
above 31 and 97 is cyclic of order 4.

The identity (1) of [D196](group-d196.md) was tested with code that
shares nothing with the released worker: it builds
$G=d\cdot\operatorname{adj}(X-F)e_0$ from a Krylov basis, checks
$\operatorname{charpoly}F=f$, finds all roots of $f$ in
$\mathbf F_{p^m}$ and compares $P(x,y)^3$ with $b(x)b(y)$ on every
pair. It passes at the witness place, at eight places over three
primes from the list, and at all four embeddings of three primes drawn
uniformly at random among the primes in $[2^{62},2^{63})$ with
$p\equiv1\bmod3$, $p\equiv\pm1\bmod8$. If the identity were false,
at most 50,472 such primes could pass at all four embeddings, out of
more than $10^{16}$. Three random primes therefore give an error
probability below $10^{-33}$. This is separate from the deterministic
proof.

At the witness $(673,283,\omega=255)$ the cross ratios take the values
$1,\omega,\omega^2$ with frequencies 1039, 578, 153 among 1,770
sampled quadruples. So a nontrivial ratio exists and $A_{257}$ is
excluded.

For the deterministic proof I recomputed the height bound from my own
parse of the input. Every recorded figure is reproduced. All 52,160
primes are distinct, increasing, in $(2^{60},2^{61})$, congruent to
1 modulo 3072 and prime. Their product has 3,129,601 bits. I then
read `cubic196.c`. It tests exactly the statement
$(X-Y)(P^3-b(X)b(Y))\equiv0$ through the nondegenerate pairing
given by the coefficient of $X^{256}$ in $h\bmod f$, it stops on a
singular $B$ rather than
skipping, and it prints a prime only after both square roots of 2 and
both cube roots of unity pass. Ten single-bit corruptions of the
input, two for each of $f,B,C,c,T$, are all rejected
([r08_negative.py](../pivot/review/r08_negative.py)). My build of the
worker then passed **all 815 packets** on this machine, with no
failure, and its concatenated output is byte-identical to the prime
list ([r08_packet.sh](../pivot/review/r08_packet.sh)).

### The prime 2

The saved OM-type recipe was used only to write down one polynomial
$b$ of degree 247. For $\beta=b(x)$ in $\mathbf Z[\pi][X]/(f)$ I
computed $\operatorname{Tr}(\beta^k)$ for $k\le257$ from the power
sums of $f$, then the characteristic polynomial $\chi$ of $\beta$ by
Newton's identities, modulo $2^{22745}$. Its Newton polygon is the
single edge from $(1,42497)$ to $(257,0)$ with all other points
strictly above (least margin $384/256$), and $v(\chi(0))=42880$.
Hence 256 roots have valuation $166+\tfrac1{256}$. This proves at once
that $f=(X-r)h$ over $K_2$ with $h$ irreducible and totally ramified,
and that $t=\beta/\pi^{166}$ is a uniformizer. Dividing out the root
$b(r)$ gives the Eisenstein polynomial of $t$. It agrees with the
saved one in all 257 coefficients modulo $2^{14}$. Its different
exponent is 2142, attained at $j=95$, and its ramification polygon
has vertices $(1,2142),(4,1848),(16,1440),(64,768),(256,0)$.
So $|\operatorname{disc}\mathbf Q(\theta)|=2^{3\cdot257+2142}=2^{2913}$.

From the polygon the conjugate distances are 4, 14, 34, 98 with
multiplicities 192, 48, 12, 3, and the Herbrand function gives upper
breaks $3,\tfrac{11}2,\tfrac{27}4,\tfrac{31}4$. Through
$K_2/\mathbf Q_2$ the last break is $\tfrac{39}8$.

For D197 I checked the local structure argument of D193 §6 and
recomputed the exponent a second way. With breaks $2,3,4$ for the
cyclotomic part and $1,\tfrac52,\tfrac{13}4,\tfrac{15}4,\tfrac{33}8,
\tfrac{35}8,\tfrac{37}8,\tfrac{39}8$ (each of rank two) for the
elementary abelian part,
$$
 \int_{-1}^{\infty}\Bigl(1-\frac1{|G^v|}\Bigr)dv
 =\frac{47}8-\frac1{12}\bigl(1-2^{-16}\bigr)=\frac{1518251}{262144}.
$$
This is the number in Serre's supplement to Dembélé's paper.

### Comparison with Hecke data

The Frobenius orders of $f$ at both places above each of the 22
rational primes equal the two orders in the Hecke survey.
For traces I computed the colours
$P(x_0,x_j)P(x_1,x_{j+1})/(P(x_0,x_{j+1})P(x_1,x_j))$ on the longest
Frobenius cycle and matched the whole sequence against every element
of the same order in $\mathrm{PGL}_2(\mathbf F_{256})$. At each of
19 places over 31, 97, 127, 193, 223, 577, 607, 673, 769, 991 exactly
one Frobenius orbit of traces matches. It is the value found in D198
and one of the two Hecke polynomials at that prime. At 31 the Hecke
polynomials are those printed in Dembélé's paper.

## 3. What this review does not cover

* How the polynomial was found (D186–D192, D194, D195). The proofs do
  not depend on it. I read D191 and D195 and skimmed the others for
  context only.
* The other 25 trace comparisons of D198, and the finite flat model
  in D199 §4.
* D200–D203. They are drafts toward identification. D200 relies on a
  December 2026 preprint that I cannot assess.
* Software correctness of GMP, FLINT, PARI and Sage is assumed.
  The cited theorem of Jones depends on the classification of finite
  simple groups.

## 4. Remarks

1. `discriminant.json` records `bound_bits` 26,787,091, while D193 §2
   derives 26,786,578. The code's bound is slightly looser. Both are
   valid and the CRT modulus exceeds both.
2. D197, D198 and D199 all rest on the group from D196. D193 §§1–3
   and §5 do not.
3. The trace comparison in D198 is up to the coefficient automorphism
   at each place. D202 sharpens this at 31 and 97. I did not check D202.
4. Everything from D186 on was uncommitted when this review was made.
   The review was run against the working tree.

## 5. Reproduction

From `dembele/pivot/review`, with SageMath 10.6 and PARI/GP 2.17:

```sh
W=/some/scratch/dir
sage -python -B r01_polys.py
python3 -B r02_export.py $W
seq 0 63 | xargs -P 7 -n 1 ./r03_run_chunk.sh $W
sage -python -B r07_crt.py $W/res
python3 -B r05_reduce.py $W/cubic 3        # then r06_cubic.gp on each case
sage -python -B r10_bound.py
python3 -B r08_negative.py $W/verify196 $W          # after building the worker, see r08_packet.sh
mkdir -p $W/out && seq 0 814 | xargs -P 6 -n 1 ./r08_packet.sh $W/verify196 $W/out
sage -python -B r11_dyadic.py $W/fAB.json
echo "fabfile=\"$W/fAB.gp\"; read(\"r12_orders.gp\")" | gp -q
sage -python -B r13_traces.py 31,97,127,193,223,577,607,673,769,991
```

The determinant recomputation took about six minutes with seven
processes on an Apple M1. The packet re-run took about 50 minutes
with six. Nothing ran on Chatelet and nothing used Magma.
