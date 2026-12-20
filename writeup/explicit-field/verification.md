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

* J.-M. Couveignes and T. Ezome.
  [Computing functions on Jacobians and their quotients](https://arxiv.org/abs/1409.0481).
  Sections 2.5–2.6.
* L. Dembélé, with a supplement by J.-P. Serre.
  [A non-solvable Galois extension of $\mathbf Q$ ramified at 2 only](https://arxiv.org/abs/0811.4379).
  Theorem 2 and [Serre's supplement](https://arxiv.org/pdf/0811.4379#page=8).
* G. A. Jones.
  [Primitive permutation groups containing a cycle](https://arxiv.org/abs/1209.5169).
  *Bull. Aust. Math. Soc.* **89** (2014), 159–165. Theorem 1.2(3).
* D. P. Roberts.
  [Nonsolvable polynomials with field discriminant $5^A$](https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/578021f52994ca7ad2dac6d5/1468015094483/RobertsNonsolvable5.pdf).
* R. Sharifi. [Algebraic Number Theory](https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html).
  Chapter 6, Ramification theory.
