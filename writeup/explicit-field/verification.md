## 7. Data and verification

The two coefficient files and the certificate in (2) specify the
example. All paths in the table are relative to
`dembele/pivot/results/` in the accompanying files.

| Section | File | Contents |
|:---|:---|:---|
| 2 | `theta_d191/polynomial257.json` | $P$ before scaling |
| 2 | `theta_d193/polynomial514.json` | $H$ over the integers |
| 2.4 | `theta_d193/discriminant.json` | Determinant reconstruction |
| 4 | `theta_d196/cache/input.bin` | $f,B_0,B_1,c,T$ |
| 4.3 | `theta_d196/primes.txt` | Split primes in batch order |
| 5.2 | `theta_d193/dyadic.json` | Basis construction |
| 5.2 | `theta_d193/eisenstein.json` | Uniformizer equation |

The `coefficients` arrays use signed hexadecimal integers, constant
coefficient first. For $P$ the triple $(a,b,d)$ represents
$(a+b\pi)/d$. For $H$ each entry is a single integer. In the binary
file read 258 coefficients of $f$ in ascending order, the upper
triangles of $B_0$ and $B_1$ in row order including the diagonal,
the 257 entries of $c$, then the upper triangle of $T$. The first
three arrays use the basis $1,\pi$. The last two use
$1,\pi,\omega,\pi\omega$. Each integer starts with a signed 32-bit
little-endian byte count. Its sign gives the sign of the integer
and its absolute value gives the length of the unsigned magnitude,
also little-endian.

**Short checks.** From the top directory, run the following commands
with assertions enabled.

```sh
sage -python -B writeup/explicit-field/check31.py
python3 -B writeup/explicit-field/check_cube.py
```

The first script checks both polynomials, the coefficient bound, the
reductions at 31 and 3, and the sign test at the real places.
The second uses only Python to check the noncube in Section 4.2.

**Full verification.** In a fresh extraction of the proof archive
check the file hashes, run the two short checks above, then run
`sh verify.sh`. The computation uses SageMath, NumPy, gmpy2 and a
C compiler with FLINT and GMP. Theorem A requires the two large
determinants. Theorem B also requires all 815 batches for (1)
and the local calculations. The final report must show zero
remaining batches. The archive includes additional comparisons
that the proofs here do not require.

The command `sh verify.sh quick` tests the installation and repeats
the local calculations, the direct polynomial check at three primes
and the first two batches for (1). It skips the large determinant
calculations and the other 813 batches. It cannot certify either
theorem by itself. The verification of the two theorems requires
no torsion data from Section 6.

## References

* R. van Bommel, E. Costa, N. D. Elkies, T. Keller, S. Schiavone and J. Voight.
  [The constructive inverse Galois problem via Hilbert modular forms: realizing the transitive group 17T7](https://arxiv.org/abs/2411.07857).
  In particular [Remark 4.3.13, with computations by N. Mascot](https://arxiv.org/pdf/2411.07857#page=25).
* R. van Bommel, E. Costa, B. Poonen and P. Srinivasan.
  [Curve equations from expansions of 1-forms at a nonrational point](https://arxiv.org/abs/2506.14026).
  Theorem 3.1.
* H. Carayol.
  [Sur les représentations $\ell$-adiques associées aux formes modulaires de Hilbert](https://numdam.org/articles/10.24033/asens.1512/).
  Theorem B and Sections 0.10 and 2.2.
* J.-M. Couveignes and T. Ezome.
  [Computing functions on Jacobians and their quotients](https://arxiv.org/abs/1409.0481).
  Sections 2.5–2.6.
* L. Dembélé.
  [A non-solvable Galois extension of $\mathbf Q$ ramified at 2 only](https://arxiv.org/abs/0811.4379).
  *C. R. Math. Acad. Sci. Paris* **347** (2009), 111–116.
  Conjecture 1, Theorem 2, Table 1 and Corollary 3.
* L. Dembélé.
  [An intriguing hyperelliptic Shimura curve quotient of genus 16](https://arxiv.org/abs/1906.06772).
  *Algebra & Number Theory* **14** (2020), 2713–2742.
  Theorem 5.1, Lemma 5.2, Remark 6.2 and Theorem 6.4.
* L. Dembélé, M. Greenberg and J. Voight.
  [Nonsolvable number fields ramified only at 3 and 5](https://arxiv.org/abs/0906.4374).
  Section 1 and Theorem 3.7.
* N. D. Elkies.
  [Answer to “Degree 17 number fields ramified only at 2”](https://mathoverflow.net/questions/172148/degree-17-number-fields-ramified-only-at-2).
  Answer to J. Rouse, MathOverflow (2015).
* B. H. Gross.
  [Modular forms (mod $p$) and Galois representations](https://doi.org/10.1155/S1073792898000531).
  *Int. Math. Res. Not.* (1998), 865–875.
* D. Harbater.
  [Galois groups with prescribed ramification](https://www2.math.upenn.edu/~harbater/amsppre.pdf).
  *Contemp. Math.* **174** (1994), 35–60. Theorem 2.25.
* X. Huang, B. Jackson, K.-H. Lee, B. Poonen, R. Pries and S. Zhang.
  [The Mathieu group $M_{23}$ is a Galois group over $\mathbf Q$](https://arxiv.org/abs/2608.08538).
  Section 3.
* G. A. Jones.
  [Primitive permutation groups containing a cycle](https://arxiv.org/abs/1209.5169).
  *Bull. Aust. Math. Soc.* **89** (2014), 159–165. Theorem 1.2(3).
* K. Khuri-Makdisi.
  [Linear algebra algorithms for divisors on an algebraic curve](https://arxiv.org/abs/math/0105182)
  and [Asymptotically fast group operations on Jacobians of general curves](https://arxiv.org/abs/math/0409209).
  See representation B in the latter.
* M. Klug, M. Musty, S. Schiavone and J. Voight.
  [Numerical calculation of three-point branched covers of the projective line](https://arxiv.org/abs/1311.2081).
* N. Mascot.
  [Computing modular Galois representations](https://arxiv.org/abs/1211.1635),
  Sections 3.6–3.7, and [Hensel-lifting torsion points on Jacobians and Galois representations](https://arxiv.org/abs/1808.03939).
  See also [LiftTors](https://github.com/nmascot/LiftTors).
* M. Musty, S. Schiavone, J. Sijsling and J. Voight.
  [A database of Belyi maps](https://arxiv.org/abs/1805.07751).
* C. Qiu.
  [Hyperelliptic Shimura curves and $L$-functions of central vanishing order at least 3](https://arxiv.org/html/2509.06175v2#S8).
  Version 2, Section 8.
* J. Rickards.
  [Improved computation of fundamental domains for arithmetic Fuchsian groups](https://arxiv.org/abs/2110.11503).
  [PARI/GP implementation](https://github.com/JamesRickards-Canada/Fundamental-domains-for-Shimura-curves).
* D. P. Roberts.
  [Nonsolvable polynomials with field discriminant $5^A$](https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/578021f52994ca7ad2dac6d5/1468015094483/RobertsNonsolvable5.pdf).
* J.-P. Serre.
  [Un complément à la Note de Lassina Dembélé](https://doi.org/10.1016/j.crma.2008.12.006).
  [Text appended to Dembélé's preprint, pp. 7–8](https://arxiv.org/pdf/0811.4379#page=7).
* R. Sharifi. [Algebraic Number Theory](https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html).
  Chapter 6, Ramification theory.
* J. Sijsling and J. Voight.
  [On explicit descent of marked curves and maps](https://jvoight.github.io/articles/birch-descent-021420.pdf).
* J. Voight and J. Willis.
  [Computing power series expansions of modular forms](https://arxiv.org/abs/1205.0045).
* J. Weinstein.
  [The local Jacquet–Langlands correspondence via Fourier analysis](https://numdam.org/articles/10.5802/jtnb.728/).
  Section 2.2 and Theorems 6.1.1–6.2.1.
* S. Zhang.
  [Rigidity to Non-Rigidity: The Inverse Galois Problem for $M_{23}$ and Beyond](https://math.mit.edu/~drew/vantage/ZhangSlides.pdf).
  VaNTAGe, 10 November 2026.
