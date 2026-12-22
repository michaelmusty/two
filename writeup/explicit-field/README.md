# A degree-514 polynomial with nonsolvable splitting field ramified only at 2

20 December 2026 · [Working draft, 19 pages](draft.pdf) ·
[Integer polynomial](../../dembele/pivot/results/theta_d193/polynomial514.json) ·
[Earlier independent review](../../dembele/certificates/review-d193-d199.md)

The paper answers three questions. What can one verify directly about
this example of Gross's conjecture at 2? What are the Galois group
and discriminants? How did the computation on a genus-64 curve lead
to an equation? The proof of Theorem A and its computational lemma
occupy pages 2–4. Both proofs are independent of the search.

## Manuscript

| Pages | Source | Argument |
|---:|---|---|
| 1–4 | [Sections 1–2](opening.md) | Gross's question, Dembélé's construction and Theorem A. Two reductions at 31 establish irreducibility, nonsolvability and minimal degree for this splitting field. The square discriminant and the first subresultant exclude odd inertia. |
| 4–5 | [Section 3](group.md#3-two-possibilities-for-the-permutation-group) | Jones's theorem gives a dichotomy. Splitting at 31 and Frobenius at 3 determine the cyclic quotient in the projective case. |
| 5–8 | [Section 4](group.md#4-a-certificate-on-pairs-of-roots) | The cubic identity and one noncube modulo 31 give a cyclic cubic quotient of a point stabilizer. This excludes the alternating group. Pass from the two conjugate factors to the group over $\mathbf Q$. |
| 8–12 | [Section 5](local.md) | Newton's inequality and the group give the signature. A local equation, conjugate distances and quadratic characters yield both discriminants and finish Theorem B. |
| 12–17 | [Section 6](discovery.md) | How earlier computations shaped the choice of curve, the 673-adic search, the functions on torsion and the recovery of the polynomial and certificate. |
| 18–19 | [Section 7 and references](verification.md) | Input formats, commands, scope of verification and sources. |

For Theorem A, read Sections 1–2 and 7. The group calculation uses
the classification of finite simple groups through
[Jones, Theorem 1.2(3)](https://arxiv.org/pdf/1209.5169#page=2).
The local root-field discriminant calculation in Section 5.2 needs
only the degree-257 factor. The signature proof and the splitting-field
calculation use the group. Equality with Dembélé's extension is open
and paused. Neither theorem depends on it.

## Following the discovery

* [Choosing a Jacobian](discovery.md#61-which-jacobian) connects
  Dembélé's two papers with the [sources for the marked curve](../../dembele/certificates/curve-construction-sources-2026-09-18.md).
* [Working at 673](discovery.md#62-why-work-at-673) explains why
  [Zhang's account of the realization of $M_{23}$](../../dembele/certificates/methodology-pivot-d158.md)
  led us to test the final equation independently of the model.
* [Testing the functions](discovery.md#63-a-common-denominator-and-a-test-in-genus-16)
  describes the two uses of Elkies's equation and the
  [degree-17 test](../../dembele/certificates/normalized-weil-d186.md).
* [Grouping the points](discovery.md#64-choosing-a-scalar-action)
  starts with Mascot's scalar sums and leads to our
  [choice of lines](../../dembele/certificates/grouping-d188.md),
  [quadratic functions](../../dembele/certificates/quadratic-d190.md)
  and [matrix reconstruction](../../dembele/certificates/production-d191.md).
* [Computation times](../timings.md) give the measurements behind
  Sections 6.2–6.5. The two runs at 213 and 512 digits took about
  27 and 103 hours on Châtelet
  (522 and 1,486 CPU-hours). Reconstruction of the degree-257
  equation then took about 30 minutes on the program's timer.

## After the first equation

The [notes for revising Sections 6 and 7](../reduction.md) link each
later decision about smaller generators to the relevant discovery
step, attribution and calculation. The current draft uses D193.
The minimal degree in Theorem A and the search for the shortest
generator of the root field are separate questions.

## Changes to review

The new arguments below postdate the [review of D193–D199](../../dembele/certificates/review-d193-d199.md#3-what-this-review-does-not-cover).
The earlier proofs remain in the original bundle.

* **Minimality.** The 255th power of Frobenius at 31 and a conjugate
  produce a faithful copy of $C_{257}^2$ supported on the two blocks.
  Its least faithful permutation degree is 514. The conclusion is
  specific to this splitting field, even for reducible equations.
* **Fixed field.** Compare [D193, Section 4](../../dembele/certificates/field-d193.md#4-the-two-group-possibilities).
  Adjoining the real cyclotomic field and the conjugate of $E^S$
  gives a 2-extension of $\mathbf Q$ with just one quadratic subfield,
  hence cyclic. The element at 3 determines $[E^S:K]$. This removes
  the ray class computation and the use of 97 in the paper.
* **Cubic witness.** Compare [D196, Section 1](../../dembele/certificates/group-d196.md#1-the-group-test).
  Three distinct roots give a cube root of $b(\alpha)$. The residue
  14 at 31 proves it generates a cubic extension. The original
  four-root witness at 673 is a cross-check. Both arguments require
  the full characteristic-zero identity from D196.
* **Signature.** A single sign test at both real places and the
  fixed-point count of an involution give $(2,256)$. The bundle
  retains the separate real-root calculation.
* **Local argument.** Check the change from $v(\pi)=1$ to
  $v_T(t)=1$, the passage from cosets to upper breaks, and the
  depth filtration over the unramified cubic field $N$. Compare
  [D193](../../dembele/certificates/field-d193.md#5-the-dyadic-root-field)
  and [D197](../../dembele/certificates/local-d197.md).

## Build and verify

From the repository root, with Python assertions enabled, run

```sh
uv run --no-project --script writeup/explicit-field/build.py
sage -python -B writeup/explicit-field/check31.py
python3 -B writeup/explicit-field/check_cube.py
python3 -B writeup/explicit-field/package.py
```

The [builder](build.py) pins Pandoc and Typst through Python packages.
The [Sage check](check31.py) reads the two polynomial files and
checks the norm, sizes, reductions at 31 and 3 and the sign in
Section 5.1. The [Python check](check_cube.py) reads the certificate
from `input.bin` or `field-proof.zip` under
`dembele/pivot/results/theta_d196/cache/`. Either path can also be
passed explicitly. The short checks alone do not prove Theorem A
or Theorem B.

The [packager](package.py) adds the PDF, both checks, a guide and
a second manifest to a copy of the [reference archive](../../dembele/pivot/results/theta_d196/field-proof.sha256).
The original stays unchanged. The local outputs `cache/paper-proof.zip`
and `cache/paper-proof.sha256` are rebuildable and excluded from Git.
Read `PAPER.md` in a fresh extraction. From its `field-proof` directory
check both manifests, run both short checks as above and run
`sh verify.sh`. See [software requirements](../../dembele/pivot/theta/README.md#reproduction-from-the-standalone-bundle).
The quick mode skips the large determinants and 813 of 815 batches.
The [independent review commands](../../dembele/certificates/review-d193-d199.md#5-reproduction)
are separate from this packet.

## Editorial and release work

1. Have an independent reader check the new arguments above. Reconcile
   notation with the reference verifiers, including their looser
   determinant bound of 26,787,091 bits in the first reconstruction.
   The paper gives 26,786,578 bits. Both suffice.
2. Check bibliography, scope and priority language. The draft claims
   no priority. Retain [Roberts's example at 5](https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/578021f52994ca7ad2dac6d5/1468015094483/RobertsNonsolvable5.pdf#page=1)
   as a precedent. [Dembélé, Greenberg and Voight](https://jvoight.github.io/articles/nonsolvable-dgv-033010.pdf#page=2)
   discuss the separate identification in that case.
3. Keep the verified $H$ as the reference polynomial. If `polredabs`
   produces a shorter equation, include it after an exact root-field
   isomorphism check, for example a polynomial giving a root of the
   new irreducible degree-514 equation in $M$.
4. Before release, measure elapsed time, peak memory and disk on a
   clean full replay. Record versions and the final archive checksum.
   Decide authorship, acknowledgements, venue and archival deposit
   before circulation. The current packet is local and has no DOI.
