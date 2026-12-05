# STEP-1 results: Stepanov's multiplicity dial reproduces the √p balance exactly, and a per-step cost growing with m gives 2/3

- **Predictions:** `docs/stepanov-toy-prereg.md`, committed at `6ad0b0d` before the code ran.
- **Code and output:** `poc/stepanov/stepanov.py`, `step1.log`, `step1.json`.
- **One change after the predictions:** the counting optimizer was vectorised with numpy, because the Python loop was
  too slow at p ≈ 10^6. Its logic is unchanged.

## Verdict

| id | statement | result |
|---|---|---|
| S1 | constructed R is nonzero and vanishes to order ≥ m at every point of S | pass: 15 of 15 constructions (p = 31, 53, 101, 151; three or four m each) |
| S2 | U-shaped error; m*/√p stable within a factor 2 | pass: m*/√p = 0.819, 0.800, 0.816, 0.816 |
| S3 | best error / √p stable within a factor 2 | pass: 2.43, 2.47, 2.45, 2.45; fitted exponent 0.501 |
| S4 | m³ counterfactual exponent in [0.60, 0.72] | pass: 0.667, with m* ~ p^0.35 |
| S5 | bound ≥ true count | pass |

## What it shows

**The balance is exact.** Over p = 10^3 to 10^6, Stepanov's bound exceeds p/2 by about p/m + (3/2)m:
- the first term is paid once, at the ends (the degree of R against its multiplicity);
- the second accumulates, from the (d−1)m²/2 extra vanishing conditions.

So m* = √(2p/3) ≈ 0.816√p and the error is √(6p) ≈ 2.45√p, which the optimizer hits to three digits. At p = 10007
the error falls from 10006 (m = 1) to 247 (m = 80) and rises again to 500 (m = 300).

**This is the same arithmetic as the Alpöge-Claude chain.** There:
- x/m is the end error of a chain of m theta lifts;
- m is the accumulated per-step error;
- balancing them gives m ≈ √x and the exponent 1/2 (Rubinstein §I.8).

Here the multiplicity m plays the role of the chain length, and the identical balance gives √p, which is the
Riemann hypothesis for this curve, up to a constant.

**Why the proof needed its heaviest machinery.** If each step's cost grows with m, so that the conditions grow like m³
instead of m², the same optimizer lands at m* ~ p^{1/3} and error ~ p^{2/3}. The fitted exponent is 0.667. Rubinstein
§I.8 says the proof would stop at 2/3 in that case (Alpöge's step 14: "one would stop at 2/3"). Keeping the per-step
cost linear is the job of the Galois-cohomology and denominator bounds.

**The constructions are real, not just counted.** For p up to 151, the linear system over F_p was solved, R formed
explicitly, and the multiplicity at every point of S checked by repeated division. Small p gives weak bounds: at
p = 151 the best bound is 88, against the true count 64 and p/2 = 75.5. The √p behaviour shows at scale.

## Limits

This is the function-field ancestor of the argument, not the argument. In the proof:
- multiplicity is replaced by p-adic divisibility of products of theta-lift matrices;
- degree is replaced by a Gaussian norm and a slope inequality;
- the per-step cost is controlled by Galois cohomology.

None of that is built here. What is built is the bookkeeping that makes the exponent 1/2, in a case where every
object can be written down.
