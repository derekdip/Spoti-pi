# STEP-1: the multiplicity balance in Stepanov's method. Predictions (written before the code runs)

## Why this toy

The Alpöge-Claude argument replaces Stepanov's multiplicity m by a chain of m theta lifts. Its exponent 1/2 comes from
balancing an end error x/m against an accumulated error m (Rubinstein §I.8). The smallest genuine instance of the
chain cannot be built here: ranks 8, 24, 40 over a degree-16 field, with a first kernel in 1536 complex variables
(Rubinstein §III.10.8). Stepanov's original method can be built exactly, and it has the same balance. This toy
builds it and measures the balance.

## Setup

- **Curve and count.** A prime p and a cubic f with nonzero discriminant mod p. S = {x in F_p : f(x)^{(p-1)/2} = 1},
  the x where f(x) is a nonzero square; |S| = p/2 + O(√p) by Hasse.
- **Auxiliary polynomial.** R(x) = Σ_{j<J} (r_{j0}(x) + r_{j1}(x) f(x)^c) x^{jp}, with c = (p-1)/2 and deg r < K.
- **Vanishing conditions.** For ℓ < m, f^ℓ R^{(ℓ)} reduces on S (where f^c = 1 and x^p = x) to a polynomial T_ℓ.
  Requiring every T_ℓ ≡ 0 identically is linear in the r's.
- **Counts.** The conditions number E = m(J + K - 1) + (d-1)m(m-1)/2, with d = 3; the unknowns number 2JK. A nonzero
  R exists when 2JK > E. Every point of S is then a root of multiplicity at least m, so m|S| ≤ deg R ≤ (J-1)p + cd + K - 1.
- **The balance.** The bound deg R / m has an end term about p·d/(2m) and an accumulated term about d·m, from the
  (d-1)m²/2 conditions. This is the analogue of x/m + m.

## Code

`poc/stepanov/stepanov.py`:
- (a) **Counting optimizer.** For each m, the best (J, K) with 2JK > E and K ≤ (p-d)/2. That K bound is the usual
  sufficient condition for R ≢ 0; the construction checks it instead of assuming it.
- (b) **Exact construction over F_p** for small p. It solves the linear system, forms R, checks R ≢ 0, and checks
  the multiplicity at every point of S by repeated division.
- (c) **A counterfactual** in which the accumulated conditions grow like m³ instead of m². This models a per-step
  cost that grows with m, as without the proof's Galois-cohomology bound.

## Predictions

| id | statement | prediction |
|---|---|---|
| S1 | for every constructed case, R ≢ 0 and every point of S is a root of multiplicity ≥ m | pass |
| S2 | the optimizer's error E(m) = bound − p/2 is U-shaped in m. For p in {1009, 10007, 100003, 1000003}, the minimizing m* has m*/√p within a factor 2 of its mean over these p | pass |
| S3 | the best error divided by √p is within a factor 2 across the same p (the 1/2 exponent) | pass |
| S4 | in the m³ counterfactual, the fitted exponent of best error against p is between 0.6 and 0.72 (the 2/3 of Rubinstein §I.8) | pass |
| S5 | the constructed bound is always ≥ the true |S| (a consistency check) | pass |

All predictions are "pass": this toy checks an understood mechanism; it is not a hypothesis test. A failure of S1 or
S5 would mean a bug.
