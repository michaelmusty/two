// The bibliography is shared by the reading pane and the searchable index.
// The third field explains the role of each work in this particular search.
const sources = {
  gross: [
    "Benedict H. Gross",
    "Modular forms (mod p) and Galois representations",
    "The question about a single ramified prime is stated explicitly in Dembélé’s Conjecture 1.",
    "https://doi.org/10.1155/S1073792898000531"
  ],
  dembele: [
    "Lassina Dembélé",
    "A non-solvable Galois extension of ℚ ramified at 2 only",
    "Conjecture 1, Theorem 2 and Table 1 give the target, the two representations and the first primes to test.",
    "https://arxiv.org/pdf/0811.4379#page=2"
  ],
  serre: [
    "Jean-Pierre Serre",
    "Un complément à la Note de Lassina Dembélé",
    "The supplement on pages 7–8 bounds wild ramification by counting quadratic characters.",
    "https://arxiv.org/pdf/0811.4379#page=7"
  ],
  dgv: [
    "Lassina Dembélé, Matthew Greenberg and John Voight",
    "Nonsolvable number fields ramified only at 3 and 5",
    "Theorem 3.7 addresses the separate question of identifying the modular and polynomial fields at 5.",
    "https://arxiv.org/abs/0906.4374"
  ],
  roberts: [
    "David P. Roberts",
    "Nonsolvable polynomials with field discriminant 5ᴬ",
    "A precedent for giving an explicit polynomial at another prime.",
    "https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/578021f52994ca7ad2dac6d5/1468015094483/RobertsNonsolvable5.pdf"
  ],
  curve: [
    "Lassina Dembélé",
    "An intriguing hyperelliptic Shimura curve quotient of genus 16",
    "Theorem 5.1 supplies seventeen markings. Theorem 6.4 points to a solvable field in genus 16.",
    "https://arxiv.org/abs/1906.06772"
  ],
  qiu: [
    "Congling Qiu",
    "Hyperelliptic Shimura curves and L-functions of central vanishing order at least 3",
    "The level in Section 8 gives a precise starting point for changing the local subgroup at 2.",
    "https://arxiv.org/html/2509.06175v2#S8"
  ],
  weinstein: [
    "Jared Weinstein",
    "The local Jacquet–Langlands correspondence via Fourier analysis",
    "The local correspondence suggested using the standard representation of S₃ on the division side.",
    "https://numdam.org/articles/10.5802/jtnb.728/"
  ],
  carayol: [
    "Henri Carayol",
    "Sur les représentations ℓ-adiques associées aux formes modulaires de Hilbert",
    "The realization in Shimura curve cohomology explains why to look for the representations in a Jacobian.",
    "https://numdam.org/articles/10.24033/asens.1512/"
  ],
  harbater: [
    "David Harbater",
    "Galois groups with prescribed ramification",
    "Theorem 2.25 singles out the solvable field that made a smaller experiment possible.",
    "https://www2.math.upenn.edu/~harbater/amsppre.pdf#page=23"
  ],
  elkies: [
    "Noam D. Elkies",
    "Answer to Jeremy Rouse, “Degree 17 number fields ramified only at 2”",
    "A model for the field of the markings and a benchmark for the output of the genus-16 calculation.",
    "https://mathoverflow.net/questions/172148/degree-17-number-fields-ramified-only-at-2"
  ],
  zhang: [
    "Shaowu Zhang",
    "Rigidity to Non-Rigidity: The Inverse Galois Problem for M₂₃ and Beyond",
    "This account of the search prompted the decision to verify the final equation directly.",
    "https://math.mit.edu/~drew/vantage/ZhangSlides.pdf"
  ],
  mathieu: [
    "Xiaoyu Huang, Blake Jackson, Kyu-Hwan Lee, Bjorn Poonen, Rachel Pries and Shaowu Zhang",
    "The Mathieu group M₂₃ is a Galois group over ℚ",
    "Section 3 illustrates how a numerical model can lead to a polynomial that admits an exact proof.",
    "https://arxiv.org/abs/2608.08538"
  ],
  lines: [
    "Raymond van Bommel, Edgar Costa, Noam D. Elkies, Timo Keller, Sam Schiavone and John Voight",
    "The constructive inverse Galois problem via Hilbert modular forms: realizing the transitive group 17T7",
    "Remark 4.3.13 credits Nicolas Mascot with the passage from 255 points to 17 scalar sums.",
    "https://arxiv.org/pdf/2411.07857#page=25"
  ],
  rickards: [
    "James Rickards",
    "Improved computation of fundamental domains for arithmetic Fuchsian groups",
    "The algorithm and PARI/GP implementation supplied a fundamental domain for the analytic calculations.",
    "https://arxiv.org/abs/2110.11503"
  ],
  expansions: [
    "John Voight and John Willis",
    "Computing power series expansions of modular forms",
    "Numerical differential expansions provided the input for recovering curve equations.",
    "https://arxiv.org/abs/1205.0045"
  ],
  belyi: [
    "Michael Klug, Michael Musty, Sam Schiavone and John Voight",
    "Numerical calculation of three-point branched covers of the projective line",
    "Products of differential expansions reveal equations in canonical coordinates.",
    "https://arxiv.org/abs/1311.2081"
  ],
  database: [
    "Michael Musty, Sam Schiavone, Jeroen Sijsling and John Voight",
    "A database of Belyi maps",
    "The work on explicit maps suggested retaining arithmetic information from marked points.",
    "https://arxiv.org/abs/1805.07751"
  ],
  descent: [
    "Jeroen Sijsling and John Voight",
    "On explicit descent of marked curves and maps",
    "Marked descent motivated using the orbit of seventeen points to fix coordinates.",
    "https://jvoight.github.io/articles/birch-descent-021420.pdf"
  ],
  basis: [
    "Raymond van Bommel, Edgar Costa, Bjorn Poonen and Padmavathi Srinivasan",
    "Curve equations from expansions of 1-forms at a nonrational point",
    "Theorem 3.1 needs a basis defined over the ground field. The markings suggested how to find one here.",
    "https://arxiv.org/abs/2506.14026"
  ],
  hecke: [
    "Eran Assaf, Angelica Babei, Ben Breen, Sara Chari, Edgar Costa, Juanita Duque-Rosero, Aleksander Horawa, Jean Kieffer, Avinash Kulkarni, Grant Molnar, Abhijit Mudigonda, Michael Musty, Sam Schiavone, Shikhin Sethi, Samuel Tripp and John Voight",
    "Hilbert modular forms package for Magma",
    "Used to reproduce Hecke data and look for primes with short Frobenius orbits.",
    "https://github.com/edgarcosta/hilbertmodularforms"
  ],
  km: [
    "Kamal Khuri-Makdisi",
    "Asymptotically fast group operations on Jacobians of general curves",
    "Representation B turns operations with divisors into linear algebra on evaluation vectors.",
    "https://arxiv.org/abs/math/0409209"
  ],
  mascot: [
    "Nicolas Mascot",
    "Hensel-lifting torsion points on Jacobians and Galois representations",
    "The strategy of finding torsion over a finite field and lifting it to higher precision.",
    "https://arxiv.org/abs/1808.03939"
  ],
  lifttors: [
    "Nicolas Mascot",
    "LiftTors",
    "The implementation used in early lifting experiments.",
    "https://github.com/nmascot/LiftTors"
  ],
  functions: [
    "Nicolas Mascot",
    "Computing modular Galois representations",
    "Sections 3.6–3.7 suggested early experiments with evaluation functions.",
    "https://arxiv.org/abs/1211.1635"
  ],
  eta: [
    "Jean-Marc Couveignes and Tony Ezome",
    "Computing functions on Jacobians and their quotients",
    "Sections 2.5–2.6 supplied the determinant approach adapted to the normalized Weil quotient.",
    "https://arxiv.org/pdf/1409.0481#page=7"
  ],
  jones: [
    "Gareth A. Jones",
    "Primitive permutation groups containing a cycle",
    "Theorem 1.2(3) reduces the possibilities for the group using a cycle with two fixed points.",
    "https://arxiv.org/pdf/1209.5169#page=2"
  ],
  local: [
    "Romyar Sharifi",
    "Algebraic Number Theory, Chapter 6",
    "Ramification theory gives the language for passing from root distances to ramification breaks.",
    "https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html"
  ]
};

// The display order also gives a complete reading order for the guided tour.
// Each position is [column, row]. A dashed edge marks an earlier influence.
const steps = [
  {
    id: "gross", pos: [0, 0], type: "context", icon: "primes",
    label: "Gross’s question", credit: "Benedict Gross",
    title: "Can one prime suffice?",
    lead: "Gross asked whether, for every prime p, there is a finite nonsolvable Galois extension of ℚ in which p is the only finite prime that ramifies.",
    art: "primes",
    heading: "Why start at 2?",
    story: "Ramification measures how a prime can acquire repeated factors in an extension. Allowing just 2 leaves very little room for a complicated symmetry group. Gross suggested keeping the representations two-dimensional and enlarging the base field. Dembélé made that idea work.",
    more: "A Galois group is solvable if it can be built in stages with abelian quotients. The conjecture asks for a group beyond that class. At 5, David Roberts gave a degree-25 polynomial. Dembélé, Greenberg and Voight also studied how that explicit field corresponds to a modular construction.",
    refs: ["gross", "dembele", "roberts", "dgv"], section: "1"
  },
  {
    id: "dembele", pos: [1, 0], type: "context", icon: "fork",
    label: "Two systems", credit: "Lassina Dembélé",
    title: "Dembélé’s construction",
    lead: "Dembélé settled existence at 2. Over the real subfield of the 32nd cyclotomic field he found two systems of Hecke eigenvalues modulo 2.",
    formula: "F = ℚ(ζ<sub>32</sub>)<sup>+</sup> &nbsp; · &nbsp; [F ∶ ℚ] = 8",
    heading: "What the search inherited",
    story: "Each system gives an extension of F with group SL₂(𝔽₂₅₆). Together they give a nonsolvable Galois extension of ℚ. The two systems suggested a shape for the roots and supplied numerical predictions against which we could test a curve.",
    more: "Hecke eigenvalues encode traces of Frobenius, the symmetry associated with a prime. Dembélé’s Table 1 gives data at 31 and 97. We reproduced those data before using the same method at other primes. The challenge was to exhibit an equation whose properties one could check directly.",
    refs: ["dembele", "hecke"], section: "1, 6.1"
  },
  {
    id: "serre", pos: [2, 0], type: "context", icon: "bound",
    label: "A local bound", credit: "Jean-Pierre Serre",
    title: "Serre’s upper bound",
    lead: "The root discriminant measures ramification on a scale that accounts for the degree of the field. Serre bounded it for Dembélé’s extension by studying what can happen at 2.",
    formula: "rd(L<sub>D</sub>) ≤ 2<sup>1518251/262144</sup>",
    heading: "A number to compare",
    story: "Serre counted quadratic characters according to their conductors, which measure how deeply ramification persists. His calculation gave us a precise question to carry into the proof. Does our polynomial reach the largest value that he allowed?",
    more: "For a number field E of degree n the root discriminant is the nth root of the absolute discriminant. The upper bound for Dembélé’s extension is about 55.394388728. The equality proved later in this map concerns the splitting field of the explicit polynomial.",
    refs: ["serre", "dembele"], section: "1, 5.5"
  },
  {
    id: "strategy", pos: [0, 1], type: "search", icon: "check",
    label: "What to certify", credit: "Zhang · M₂₃",
    title: "Verify the final equation",
    lead: "The search had stalled on a geometric question. Could we prove that the curve we had computed was the intended Shimura curve?",
    formula: "Model &nbsp; → &nbsp; equation &nbsp; → &nbsp; proof",
    heading: "What changed the plan",
    story: "Shaowu Zhang’s account of the M₂₃ computation showed how a numerical model could guide the discovery of an equation. We chose to continue with a candidate curve and require an independent proof from the final coefficients.",
    more: "Huang, Jackson, Lee, Poonen, Pries and Zhang used this separation in their work on the Mathieu group. Here a wrong curve, torsion space or grouping might have wasted the calculation. Once we had an equation, the tests for Gross’s conjecture would apply regardless of how we found it.",
    refs: ["zhang", "mathieu"], section: "6.2"
  },
  {
    id: "degree", pos: [1, 1], type: "search", icon: "blocks",
    label: "Why 514?", credit: "Dembélé · Mascot",
    title: "Two blocks of 257",
    lead: "The 65,535 nonzero vectors of a two-dimensional space over 𝔽₂₅₆ lie on 257 lines. Each line has 255 nonzero vectors. We wanted one root per line.",
    art: "blocks",
    heading: "Why double the degree?",
    story: "Dembélé’s Theorem 2 points to ℚ(√2) as a field over which one block makes sense. Conjugating √2 to −√2 gives a second block over ℚ. Together they suggest 514 roots.",
    more: "In a computation reported by van Bommel and coauthors, Nicolas Mascot replaced 255 nonzero torsion points with 17 sums over scalar orbits. We tried the same operation over a larger finite field. The technical challenge was to recover the scalar action itself.",
    refs: ["dembele", "lines"], section: "1, 6.4"
  },
  {
    id: "curve", pos: [2, 1], type: "search", icon: "curve",
    label: "A genus-64 curve", credit: "Dembélé · Qiu",
    title: "Why go up to genus 64?",
    lead: "Dembélé’s genus-16 quotient led to a solvable torsion field. A change of level at 2 suggested looking on a three-sheeted cover for the two nonsolvable systems.",
    formula: "Y → C &ensp; · &ensp; 2(64 − 1) = 3(30) + 36",
    heading: "How the markings helped",
    story: "Seventeen special points could fix coordinates in projective 15-space. Using the degree-17 field given by Elkies, we matched this frame to a trace-zero basis. We recovered 91 quadrics for the genus-16 curve C and then a cubic cover Y.",
    more: "We changed the level described by Qiu. In the local correspondence described by Weinstein, a reflection subgroup of S₃ has index three and fixes a line in the standard representation. Carayol’s work pointed to the Jacobian. The cover has ramification contribution 36, giving genus 64 by Riemann–Hurwitz. Rickards’s algorithm and the expansions of Voight and Willis gave numerical input. Work on Belyi maps and marked descent suggested using the markings to find a rational basis, the input needed in the recovery theorem of van Bommel and coauthors. The Shimura interpretation remains unproved.",
    refs: ["curve", "qiu", "weinstein", "carayol", "elkies", "rickards", "expansions", "belyi", "database", "descent", "basis"], section: "6.1"
  },
  {
    id: "prime", pos: [2, 2], type: "search", icon: "prime",
    label: "Why 673?", credit: "Dembélé · Mascot",
    title: "Find short orbits",
    lead: "For Mascot’s lifting strategy the cost depends on how long it takes Frobenius to return a torsion point to itself. A short orbit means a smaller finite field.",
    formula: "Frobenius order 17 at 673",
    heading: "The choice of prime",
    story: "At 31 and 97 the orders in Dembélé’s data were large. At a prime above 17 both systems had order 17, but the marking degenerated. At 673 one system had order 17 and the markings still worked.",
    more: "At 31 the orders were 255 and 257. At 97 they were 51 and 257. The Hecke survey pointed to 673, where direct counts gave 670 points on C and 692 on Y, as predicted. These checks helped select a search prime. The only ramified finite prime in the finished field is 2.",
    refs: ["dembele", "hecke", "mascot"], section: "6.2"
  },
  {
    id: "torsion", pos: [1, 2], type: "search", icon: "layers",
    label: "Lift the torsion", credit: "Khuri-Makdisi · Mascot",
    title: "Lift one point per orbit",
    lead: "The Jacobian of Y is a group built from divisors on the curve. We worked with points killed by multiplication by 2, starting with their reductions in characteristic 673.",
    formula: "65,535 ÷ 17 = 3,855 orbits",
    heading: "From points to linear algebra",
    story: "Khuri-Makdisi represents divisors by spaces of sections evaluated at many points. Following Mascot’s strategy, we lifted one representative per Frobenius orbit and obtained its conjugates by symmetry.",
    more: "Early experiments used Mascot’s LiftTors. For genus 64 we implemented Newton iteration on products of sections. For example, the products g = A², h = AB and g′ = B² satisfy gg′ = h². Normalizing these relations let us increase 673-adic precision without following the individual points of a divisor.",
    refs: ["km", "mascot", "lifttors"], section: "6.2"
  },
  {
    id: "weil", pos: [0, 2], type: "search", icon: "wave",
    label: "A common pole", credit: "Couveignes · Ezome",
    title: "Control the denominators",
    lead: "An early choice of evaluation function failed even at 852 digits. If each point brings different primes into a denominator, a sum can be very expensive to recover.",
    formula: "U<sub>T</sub>(D) = f<sub>T</sub>(D) / f<sub>T</sub>(D + T)",
    heading: "The change of function",
    story: "We divided a Weil function by its translate. The arbitrary scale cancels, and one fixed theta divisor controls the poles for every torsion point T. We adapted Couveignes and Ezome’s determinant method to compute the values.",
    more: "On the space of degree-63 divisor classes, Θ consists of effective classes. The divisor of the quotient is four times the difference between the translate of Θ by T and Θ itself. The poles are bounded by 4Θ independently of T. We evaluated at one rational class away from Θ. The uniform bound is at places of good reduction.",
    refs: ["functions", "eta"], section: "6.3"
  },
  {
    id: "elkies", pos: [0, 3], type: "search", icon: "test",
    label: "Test in genus 16", credit: "Harbater · Elkies",
    title: "A known answer at 31",
    lead: "Before evaluating all 3,855 orbits on Y, we returned to the smaller curve C. Its solvable torsion field let us test the method against an equation already given by Elkies.",
    formula: "306 entries &nbsp; · &nbsp; 220 → 256 digits",
    heading: "What the test established",
    story: "We withheld the known coefficients during reconstruction. The recovered degree-17 field was exactly isomorphic to the one defined by Elkies’s polynomial. The largest matrix entry needed 956 bits, compared with 2,294 for the largest polynomial coefficient.",
    more: "Harbater proved a uniqueness result for the solvable field. Dembélé connected it with the genus-16 curve. Elkies’s equation served twice, first to choose coordinates and then to check the output. This solvable field is distinct from the 17T7 example that suggested scalar sums.",
    refs: ["elkies", "harbater", "curve"], section: "6.3"
  },
  {
    id: "lines", pos: [1, 3], type: "search", icon: "lines",
    label: "Choose 257 lines", credit: "Weil pairing",
    title: "Which points go together?",
    lead: "The obvious scalar action made every line fixed by Frobenius. We expected just two fixed lines and fifteen cycles of length 17. The order of Frobenius alone could not tell us which points to group.",
    formula: "17 possible axes &nbsp; → &nbsp; 136 pairs",
    heading: "A finite search",
    story: "The Weil pairing cut the list of possible axes down to seventeen. Two bounded tests on line sums singled out the pair with slopes 132 and 203. We used those axes to sum the 255 nonzero values on each line.",
    more: "The pairing must vanish on each candidate axis in its binary exponent form. For each unordered pair we changed coordinates so that the eigenvalues were reciprocal. Both tests reused the same data at 213 digits, so the choice was evidence for the search. The proof from the equation bypasses this choice.",
    refs: ["lines", "dembele"], section: "6.4"
  },
  {
    id: "quadratic", pos: [2, 3], type: "search", icon: "matrix",
    label: "Quadratic basis", credit: "Walsh transforms",
    title: "Why quadratics suffice",
    lead: "Recovering a polynomial one coefficient at a time would have required enormous precision. Instead we searched for a basis of functions on the 257 lines whose products were small enough to reconstruct.",
    formula: "Degree 7 → 5 &nbsp; · &nbsp; 604 → 431 digits",
    heading: "The new construction",
    story: "We combined one constant, one line sum and 255 quadratic functions built from pairs of torsion values. The Weil pairing supplied signs. Walsh transforms computed the signed sums efficiently. The evaluation matrix had full rank modulo 673.",
    more: "The technique builds on the normalized values and scalar sums in the previous steps. With cubic functions, a product of two basis functions and one line sum has degree seven. Quadratics reduce that to five. The digit counts are estimates based on 405 bits per factor. We worked at 512 digits and held back the last digits to check the reconstructed entries.",
    refs: ["lines", "eta"], section: "6.5"
  },
  {
    id: "polynomial", pos: [1, 4], type: "search", icon: "polynomial",
    label: "Degree 514", credit: "The polynomial",
    title: "Recover the equation",
    lead: "Two symmetric trace matrices encode the sums over lines. Their 66,306 upper-triangular entries fitted at 480 and 496 digits and agreed through digit 512.",
    formula: "H = f f<sup>ι</sup> = A² − 2B²",
    heading: "From 257 to 514",
    story: "We recovered f as det(XB₀ − 4B₁) divided by det B₀, using 8,937 split primes. Write f = A + √2 B. Multiplying by its conjugate gives a monic polynomial H of degree 514 with integer coefficients.",
    more: "The two matrices describe a trace pairing and multiplication by the scaled line sums. After undoing the scaling, all 258 coefficients agreed with the product over the computed lines modulo 673⁵¹². This gave a candidate. Every step of the proof starts afresh with exact integer data.",
    refs: [], section: "6.5, 2.1"
  },
  {
    id: "cycles", pos: [0, 4], type: "proof", icon: "cycle",
    label: "Reduce at 31", credit: "Nonsolvability",
    title: "One prime, two patterns",
    lead: "There are two ways to reduce √2 modulo 31. Substituting 23 gives an irreducible polynomial of degree 257. Substituting 8 gives two linear factors and one of degree 255.",
    formula: "257 &ensp; | &ensp; 1 + 1 + 255",
    heading: "What the cycles force",
    story: "These factorizations prove irreducibility of H and exhibit a 255-cycle in a transitive group on 257 letters. A solvable group of this prime degree would have order dividing 257 × 256. The factor 17 in 255 makes that impossible.",
    more: "Raising the Frobenius permutation to the 255th power leaves a 257-cycle on a single block. A conjugate gives a disjoint one on the other block. Together they generate C₂₅₇ × C₂₅₇, whose least faithful permutation degree is 514. This proves minimality for this splitting field alone.",
    refs: [], section: "2.1–2.2"
  },
  {
    id: "ramification", pos: [0, 5], type: "proof", icon: "shield",
    label: "Only at 2", credit: "Gross’s conjecture",
    title: "Rule out every odd prime",
    lead: "Factoring the entire discriminant would be costly. Two exact calculations on f control all odd primes at once.",
    formula: "gcd(|N(D)|, |N(J)|) = 2<sup>44847</sup>",
    heading: "Why this proves the claim",
    story: "D is the discriminant of f and J is its first principal subresultant with its derivative. The gcd shows that at an odd prime there can be at most one double root. Inertia could then only swap two roots. The square discriminant rules out even that swap.",
    more: "Both blocks are unramified away from 2, and so is the quadratic base. A nontrivial extension of ℚ must ramify at a finite prime. Together with nonsolvability at the preceding stop, this gives an explicit example for Gross’s conjecture at 2, independently of the full group calculation.",
    refs: ["gross", "dembele"], section: "2.3–2.4"
  },
  {
    id: "group", pos: [2, 4], type: "proof", icon: "group",
    label: "The full group", credit: "Gareth A. Jones",
    title: "Which symmetry group?",
    lead: "Jones’s theorem applied to the 255-cycle leaves two possibilities on one block after the square-discriminant check. One is alternating. The other acts on a projective line.",
    formula: "Gal(L/ℚ) ≅ SL₂(𝔽₂₅₆)² ⋊ C₈",
    heading: "An identity on pairs",
    story: "We found an exact cubic identity on distinct pairs of roots. A noncube modulo 31 then gives a cubic quotient of a point stabilizer, impossible in the alternating case. Frobenius at 3 helps pin down the cyclic action.",
    more: "A cubic character of the determinant on pairs of line representatives suggested the certificate. We checked the identity using 52,160 primes and an integer bound. At 31 the relevant residue is 14, with 14¹⁰ ≡ 25 modulo 31. Over ℚ a generator of C₈ swaps the factors and its square raises matrix entries to the fourth power.",
    refs: ["jones", "dembele"], section: "3–4, 6.6"
  },
  {
    id: "discriminant", pos: [2, 5], type: "proof", icon: "bound",
    label: "Discriminants", credit: "Serre’s method",
    title: "Attaining Serre’s bound",
    lead: "For our splitting field L the upper bound in Serre’s calculation is attained. We determined the local ramification directly from the degree-257 equation and the group.",
    formula: "rd(L) = 2<sup>1518251/262144</sup> ≈ 55.39439",
    heading: "What forces equality",
    story: "The last ramification break is 15. A cyclotomic automorphism forces all eight conductor levels from 2 through 16 in steps of two. Counting the characters at those levels gives the exact root discriminant.",
    more: "At conductor exponent 2j there are 3 × 4ʲ⁻¹ characters, for j from 1 to 8. Their contribution to the relative different is 1,004,886. The field generated by one root is much smaller than L. It has signature (2, 256) and absolute discriminant 2²⁹¹³.",
    refs: ["serre", "local"], section: "5"
  },
  {
    id: "identity", pos: [1, 5], type: "open", icon: "question",
    label: "The same field?", credit: "An open question",
    title: "Is it Dembélé’s field?",
    lead: "The groups agree. The explicit splitting field reaches Serre’s upper bound for Dembélé’s extension. Those facts still leave open whether the two global extensions coincide.",
    formula: "L &nbsp; ≟ &nbsp; L<sub>D</sub>",
    heading: "Where the result stands",
    story: "The polynomial already gives an explicit example for Gross’s conjecture at 2. Identifying it with Dembélé’s field would connect two constructions of an extension. That is a separate theorem to seek.",
    more: "Matching Frobenius data at selected primes is useful evidence but does not by itself identify the fields. At 5, Dembélé, Greenberg and Voight addressed a similar comparison with a polynomial of Roberts. Their example shows why it is worth asking the extra question here.",
    refs: ["dembele", "serre", "dgv", "roberts"], section: "1"
  }
];

const edges = [
  ["gross", "dembele"], ["dembele", "serre"], ["gross", "strategy"],
  ["dembele", "degree"], ["degree", "curve"], ["curve", "prime"],
  ["degree", "torsion"], ["prime", "torsion"], ["torsion", "weil"],
  ["weil", "elkies"], ["torsion", "lines"], ["lines", "quadratic"],
  ["elkies", "polynomial"], ["lines", "polynomial"], ["quadratic", "polynomial"],
  ["polynomial", "cycles"], ["cycles", "ramification"], ["polynomial", "group"],
  ["group", "discriminant"], ["ramification", "identity"], ["discriminant", "identity"],
  ["strategy", "cycles", "left"], ["serre", "discriminant", "right"]
];
