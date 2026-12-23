# A shorter equation for the same field

23 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3) ·
[Search results](../dembele/pivot/height/README.md) ·
[New line sums](../DECISIONS.md#closing-the-aa-ac-and-cc-comparison) ·
[Products on a line](../DECISIONS.md#quadratic-products-on-a-single-line) ·
[Power bases](../DECISIONS.md#how-far-can-a-polynomial-change-of-generator-go) ·
[Attributions](../REFERENCES.md#sources-for-the-degree-bound)

The [draft](explicit-field/draft.pdf) and the [map](explorer.md)
follow the route to the first polynomial, D193. The reduction work
started after we had that equation. Its natural place in the paper is
a short discussion after Section 6.6, with the reproducible checks
in Section 7. On the map it can branch from
[Recover the equation](https://michaelmusty.github.io/two/#map/polynomial).
The exact proof of the field's properties continues to start from D193.

## Two different questions about size

Section 2 proves that 514 is the smallest degree of a polynomial
with **this splitting field**. Issue 3 fixes the **root field**
and asks for its shortest integral generator, using PARI's
`polredabs` convention. Changing a generator can change the
coefficients by thousands of bits while preserving both fields.

The [pass-eight generator](../dembele/pivot/height/followup.md#equations-and-maps)
has $T_2$ between 8,240,444.2666 and 8,240,444.2667. It minimizes
$T_2$ up to sign among integral generators in the
[15,354,111 tested pair spans](../dembele/pivot/height/followup.md#the-minimum-over-all-pairs).
The [absolute bound](../dembele/pivot/height/polredabs-bound.md)
puts the true minimum below 3,190. The smaller coefficient maximum
of 3,375 bits belongs to a different translate. Neither is canonical.

## A second use of the ramification proof

**Suggested link from [Rule out every odd prime](https://michaelmusty.github.io/two/#map/ramification).**
[Sections 2.3 and 2.4](explicit-field/opening.md#23-one-check-for-all-odd-primes)
show that at every odd prime at least 256 of the 257 roots
remain distinct. This answers another question. How far can we
get by taking a polynomial in a known generator? If a denominator
at an odd prime helped, clearing it would give a nonzero polynomial
vanishing at those 256 roots. A polynomial of degree 255 cannot
do that.

**For the discussion after Section 6.6.** We repeated this check
on seven reduced equations. Combining the restriction at odd
primes with the order index at 2 and interpolation on the complex
roots gave a [minimum through degree 255](../dembele/pivot/height/power-degree.md)
in all eight cases. In the power basis of the shortest generator
found so far, any shorter generator must use the last power, 256.
The odd part of the integer denominator of its coefficient exceeds
$2^{3339}$. This is one reason to search in the full ring of
integers. It says nothing about the coefficient sizes of the
eventual defining equation. See the [sources](../REFERENCES.md#sources-for-the-degree-bound).

## Which choices would a reader want explained?

The links in the first column identify existing steps. The other
columns describe the later questions those steps raised.

| Paper and map | Influence on the choice | What the project established |
|---|---|---|
| [§6.2](explicit-field/discovery.md#62-why-work-at-673) · [Lift the torsion](https://michaelmusty.github.io/two/#map/torsion) | Kamal Khuri-Makdisi's evaluation spaces and Nicolas Mascot's strategy of lifting torsion make it possible to reuse one representative per Frobenius orbit. | The [D187 archive](../dembele/certificates/trace-d187.md) already supplies AA. Computing just CC lets us lift the mixed product AC using the sign at 673. |
| [§6.3](explicit-field/discovery.md#63-a-common-denominator-and-a-test-in-genus-16) · [A common pole](https://michaelmusty.github.io/two/#map/weil) | Jean-Marc Couveignes and Tony Ezome supplied the determinant method for evaluating functions on Jacobians. Changing the evaluation point has precedents in the [reduction literature](../dembele/pivot/height/ratios.md#where-the-literature-points). | The [common pencil](../dembele/pivot/height/functions17.md#a-mixed-evaluation-on-the-genus-64-curve) fixes signs. A [second determinant formula](../dembele/pivot/height/mixed112.md#a-second-determinant-formula) agrees through 112 digits on two labels. |
| [§6.3](explicit-field/discovery.md#63-a-common-denominator-and-a-test-in-genus-16) · [A known answer at 31](https://michaelmusty.github.io/two/#map/elkies) | Lassina Dembélé's genus-16 result and Noam Elkies's degree-17 equation gave a field in which we could measure improvements exactly. | On this [solvable control](../dembele/pivot/height/functions17.md#minimum-for-all-six-products-together), combining two centered generators and dividing by 8 lowered $T_2$ by a factor of about 54. This is the reason to allow denominators in the new search. |
| [§6.4](explicit-field/discovery.md#64-choosing-a-scalar-action) · [Choose 257 lines](https://michaelmusty.github.io/two/#map/lines) | Mascot's calculation in Remark 4.3.13 of the 17T7 paper suggested scalar sums. The 17T7 example and the solvable control play different roles. | We kept the [D188 slopes](../dembele/certificates/grouping-d188.md). All three functions [separate the lines modulo 673](../dembele/pivot/height/mixed673.md). This is a finite-field test. |
| [§6.5](explicit-field/discovery.md#65-why-quadratic-functions-suffice) · [Why quadratics suffice](https://michaelmusty.github.io/two/#map/quadratic) | The D190 quadratic functions supplied enough coordinates to recover the field. Could a few of them also give a short generator? | [Every possible minimizer uses all 255](../dembele/pivot/height/torsion.md) in that particular basis. A function evaluated at a new point can have all those coordinates at once. |
| [§6.5](explicit-field/discovery.md#65-why-quadratic-functions-suffice) · [Recover the equation](https://michaelmusty.github.io/two/#map/polynomial) | Once the [integral basis](../dembele/pivot/height/portable.md) is known, we can search for a single element using relative traces. | The [AA control](../dembele/pivot/height/mixed112.md#control-on-aa) recovered the original numerator and denominator using 104 digits and checked eight further digits. The original field construction used 512 digits. These are different computations. |

## Products on a single line

**Suggested branch from [Choose 257 lines](https://michaelmusty.github.io/two/#map/lines).**
What happens if we keep track of which two points on a line we
multiply? The 255 possible scalar ratios give 128 products after
we exchange the two points and sum over the line. The first
calculation grouped these into 20 sums. The action on scalar
ratios suggested by [D202](../dembele/certificates/oriented-traces-d202.md)
let us recover [128 separate columns](../dembele/pivot/height/line-pairs.md)
by weighting the sums. This used the same data as the original search.

**For Sections 6.4 and 6.5.** The 128 columns, the original generator
and the constants span 130 dimensions over $\mathbf Q(\sqrt2)$.
Their span contains the square of the original generator. Even
allowing fractions that give algebraic integers, the shortest generator
here is still the original one after centering, up to sign. The
[proof](../dembele/pivot/height/line-pairs.md#why-cancellation-cannot-suffice)
uses the recovered elements. Their geometric interpretation is
conditional. Distinguish these products from the 255 sums over pairs
**outside** a line in [Why quadratics suffice](https://michaelmusty.github.io/two/#map/quadratic).
The [source notes](../REFERENCES.md#sources-for-products-on-a-single-line)
trace the two constructions.

## Material for the next revision

**Suggested text after Section 6.6.** Once we had a defining
equation, we could reverse the use of traces in Section 6.5.
For a second function on the same lines, we computed its traces
against the first 257 powers of the known generator, beginning
with 1. Each trace provides a congruence over the quadratic
subfield. In a test on the original line sum we recovered both
its denominator and its 514 integral coordinates without prescribing
the primes of the denominator. We verified uniqueness in an explicit
size range. The test used the field already constructed.

**Suggested map question.** Why go back to the curve after finding
the polynomial? Even allowing powers through 255 of the original
generator with coefficients in the quadratic subfield gives
[no further improvement](../dembele/pivot/height/power-degree.md) over centering.
The degree-17 test suggested changing the evaluation point and
combining the resulting functions. In degree 17 a division by 8
helped. In degree 514 the three recovered columns together with 1
already give every integral combination over $\mathbf Z[\sqrt2]$
in their span. Centering AA still wins up to sign.

**Result for the paper.** We [recovered AC and CC](../dembele/pivot/height/mixed112.md#completed-comparison)
at 104 and 108 digits, respectively, and checked both through 112.
The predicted odd factors agreed. AC saved four powers of 3 but
required three more powers of 2 than AA. Its denominator was about
1.51 times as large. The [table and proof](../dembele/pivot/height/mixed112.md)
give the scales and minima. The full comparison concerns the recovered
elements. The geometric interpretation remains conditional.

The [run records](../REFERENCES.md#evidence-for-the-completed-line-sums)
give 13 h 32 min elapsed and 211.66 CPU-hours including the pilot.
Keep these separate from the [cost of discovering D193](timings.md).
The canonical generator, its tie comparisons and identification
with Dembélé's extension remain open.
