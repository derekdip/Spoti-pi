# LIN-1 results: the linear-term match is Kronecker's limit formula, exact to 60 digits; no classical object in Q(i) has both properties the argument needs

- **Predictions:** `docs/lin1-prereg.md`, committed at `0b3fba2` before the code ran.
- **Code and output:** `poc/stepanov/lin1.py`, `lin1.log`, `lin1.json`.
- **Post-hoc fits:** `lin1_posthoc.py`, `lin1_posthoc.log`, not preregistered.
- **One change after the predictions:** L′/L(1, χ) is computed from generalised Stieltjes constants instead of mpmath's
  `dirichlet`, which hung at D = −7. At D = −4 the two agree to 60 digits.

## Verdict

| id | statement | result | |
|---|---|---|---|
| K1 | D = −4: log Ω = γ + log π − L′/L(1, χ_{−4}), Ω = Γ(1/4)^4/(4π²) | difference 3e-61 | pass |
| K2 | 13 discriminants, class numbers 1, 3, 5, 7, Ω = geometric mean of 4π y \|η(τ)\|^4 | all differences ≤ 2e-60 | pass |
| R1 | (P − M)/√x in [−3, 3] on real primes up to 10^7 | min −0.098, max 0.101 | pass |
| A1 | lemniscate size ratio ≥ 1.7 at n = 401 | 1.46 | **fail as written** |
| T1 | 4^k r_k integral, k ≤ 100 | worst error 1e-330 | pass |
| T2 | theta size ratio in [0.8, 1.2] at n = 400 | 0.705 | **fail as written** |
| T3 | theta divisibility ratio ≤ 0.5 at n = 400 | 0.068 | pass |

**A1 and T2 failed because the thresholds were badly chosen, not because the growth rate was wrong.** The ratio to
n log n converges slowly, since the term linear in n is large at n = 400. The post-hoc fits of
α n log n + β n + c log n + d show the predicted leading coefficients:
- **Lemniscate size:** α = 2.000 and β = −3.235. The prediction from the radius of convergence R = ϖ/√2 is
  −2(1 + log R) = −3.235, a match to three digits.
- **Theta size:** α = 0.986, close to 1. This fit uses only 4 points.

## What it shows

1. **The pivot is exactly Kronecker's limit formula.** The coefficient of a on the divisibility side,
   −1 − γ + L′/L(1, χ), and on the size side, −1 − log Ω − log v + log π, agree exactly when the period satisfies
   log Ω = γ + log(2π/√|D|) − L′/L(1, χ_D). This holds to 60 digits for every discriminant tested, including class
   numbers 3, 5 and 7, with Ω the geometric mean over ideal classes of 4π y |η(τ)|^4. So the explainer's claim that
   "the linear terms on the two sides agree" is the classical Chowla–Selberg/Kronecker identity, and it checks out
   exactly.

2. **On actual primes, the target inequality holds with room to spare.** For D = −4 and a = x ≤ 10^7, P − M stays
   within ±0.10√x. It is the smoothed combination G(x) − G_χ(x). Under RH each term is at most 0.046√x by the
   explicit formula, so the observed size fits. The argument has to prove this √x behaviour; the data has it.

3. **Each classical object in Q(i) has exactly one of the two needed properties.**

   | object | size (log of square) | divisibility at inert primes |
   |---|---|---|
   | lemniscate numbers A_n | 2 n log n: **twice too large** (α = 2.000) | **full**, up to rounding: the n-th term divisible by p^⌊np/(p²−1)⌋, with a linear shortfall of about 0.37n against the exact truncated model at n = 401 (defect D1) |
   | normalised theta derivatives 4^k r_k of Z[i] | about n log n: **Gaussian, as needed** (α ≈ 0.99) | **deficient**: about 7% of n log n; v_3 = 48 against 3n/8 = 150 at n = 400 |

   The argument needs both properties at once. Rubinstein quotes this as hypothesis (B): integrality of the theta
   kernels in the coordinates of the height-two logarithm, taken from the Lean development. That is the one
   ingredient with no classical model in this setting. Everything on either side of it (Landau's lemma, the
   Kronecker pivot, the m-balance) is classical or checked here.

4. **A correction to the "full model" in the predictions.** The asymptotic n(log n − γ + L′/L(1, χ_{−4})) leaves out
   the ramified prime 2, which is not inert. The correct asymptotic subtracts log 2: the coefficient becomes −1.025.
   Against that, the lemniscate's shortfall is about −1.07 + 0.69 = −0.38 per unit n, consistent with the −0.37
   measured against the exact truncated model. The difference is all rounding loss (D1). In the argument it is
   removed by the large weight b.

## Where this leaves the dissection

- **Classical and checked here:** the reduction to a one-sided prime bound (step 1), the linear-term identity (step 4's
  pivot), and the √ balance (step 7, STEP-1).
- **The new local ingredient:** hypothesis (B), full inert-prime divisibility together with Gaussian size. In Q(i) the
  lemniscate has one property and the theta function the other.
- **The new global ingredients:** denominator control by Galois cohomology (step 5) and filling by the trace formula
  (step 6).
- **The natural next computation:** look for a small explicit object with both properties. One route is the
  explainer's suggestion of theta kernels written in height-two logarithm coordinates; another is ℘ derivatives with
  the Katz/Bannai–Kobayashi factors. Finding one, or seeing why every small candidate fails, is how to understand
  hypothesis (B).
