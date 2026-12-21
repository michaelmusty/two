# Review scripts for the degree-514 polynomial

These scripts belong to the [independent review](../../certificates/review-d193-d199.md)
of D193–D199. They were written in a separate session and import nothing
from `../theta`. They read only

* `../results/theta_d191/polynomial257.json` and `../results/theta_d193/polynomial514.json`,
* `../results/theta_d196/cache/input.bin`, `primes.txt`, `verified.json` and the receipts,
* `../results/theta_d193/dyadic.json` (as a recipe for one polynomial) and `eisenstein.json` (for comparison),
* `../results/frobenius_order_scan_raw.txt` and `../results/theta_d198/traces.json` (for comparison).

Tools: SageMath 10.6 (`sage -python`), PARI/GP 2.17, a C compiler with Sage's FLINT.
`SCRATCH` is any empty directory. About 60 MB of intermediate files are written there.

| Script | What it does |
| --- | --- |
| `r01_polys.py` | rebuilds $f$ and $H$ from the degree-257 file, checks hashes, integrality, weights and factor degrees |
| `r02_export.py` | writes $f=A+\sqrt2B$ for PARI |
| `r03_worker.gp`, `r03_run_chunk.sh` | residues of $`\mathrm{disc}\,f`$ and of the first subresultant at primes below $2^{63}$ |
| `r04_direct_det.gp` | the two Sylvester determinants computed directly at five primes |
| `r07_crt.py` | CRT, comparison with the recorded hashes, square test, gcd of norms |
| `r05_reduce.py`, `r06_cubic.gp` | own parser of the proof input; the cubic identity tested on all pairs of roots |
| `r08_negative.py` | the released worker must reject corrupted inputs |
| `r08_packet.sh` | re-runs one packet of the 815 with a local build of the released worker |
| `r09_small.gp` | units modulo 32, ray class group, Newton polygon at $\pi$, real roots |
| `r10_bound.py` | height bound of D196, prime list, release hashes, receipts |
| `r11_dyadic.py` | total ramification at 2, the exponents 2142 and 2913, the ramification polygon |
| `r12_orders.gp` | Frobenius orders at the 22 survey primes |
| `r13_traces.py` | trace classes of Frobenius from the cubic pairing, matched in $`\mathrm{PGL}_2(\mathbf F_{256})`$ |
| `chat.py` | helper for Chatelet. It was not needed. Nothing in the review ran remotely. |
