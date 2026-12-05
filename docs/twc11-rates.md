# TWC-11 (exploratory): how often the order-12 central values vanish, out to p = 200 000

Follow-up to TWC-10, whose R1 ("flat rate") failed. Not preregistered; descriptive.
Code: `poc/stepanov/twc11_cdist.py`, `twc11_zeros.py` and `twc11_fit.py`.

## Method and validation

- Double-precision elliptic Gauss sums: sl(x+iy) is computed by the lemniscatic addition formula from real-argument
  values.
- **Validation**:
  - zero sets agree with the exact mod-p series data at all **451/451** primes below 16 000, for sl, 1/sl and cl;
  - sl zeros agree with exact data below 32 000 (25/25);
  - cofactor fits 2^k·p^{3/4}·c are exact to ≤ 5e−10 in all 1122 sl cases.
- Data: 4472 primes p ≡ 1 (mod 12) below 200 000. One trial per conjugate orbit, since conjugate positions vanish
  together.

## Results

**1. The cofactor c is not bounded** (sl {7, 11}, 1122 primes):

| p range | zero rate | P(c = 1) | mean log c | max c |
|---|---|---|---|---|
| 0–5k | 0.171 | 0.71 | 0.40 | 13 |
| 20–40k | 0.075 | 0.53 | 0.87 | 33 |
| 120–160k | 0.072 | 0.51 | 1.08 | 121 |
| 160–200k | 0.057 | 0.61 | 0.74 | 121 |

Typical c stays tiny: the median is 1 throughout. But the tail grows slowly, and the chance that c = 0 shrinks.

**2. Every class decays slowly, with large class-dependent amplitudes** (ML fit rate = A·p^{−θ}, bootstrap SE):

| series, class s | zeros / trials | 0–3k | 130–200k | θ |
|---|---|---|---|---|
| sl, 3/4 | 89 / 2260 | 0.094 | 0.026 | 0.22 ± 0.06 |
| 1/sl, 3/4 (U) | 177 / 2260 | 0.189 | 0.061 | 0.22 ± 0.04 |
| cl, 3/4 | 518 / 4424 | 0.185 | 0.108 | 0.13 ± 0.03 |
| cl, 1/2 | 230 / 13 416 | 0.040 | 0.015 | 0.20 ± 0.05 |
| cl, 1/4 | 20 / 4424 | 0.022 | 0.004 | ≈ 0.3 (few zeros) |
| sl, 1/4 / 1/sl, 1/4 | 0 / 2260 and 1 / 2260 | 0 | 0 | — |

## Revised picture

- **Not structural, and not coincidence.** No root number, square decomposition, or residue rule forces these zeros
  (TWC-8, TWC-9), and they thin out with p.
- **Discretization.** The central value is (forced Stickelberger p-power) × (2-power) × c, with c an algebraic integer.
  Where the forced p-divisibility is largest (s = 3/4), c is typically 1–3. The chance that c happens to be exactly 0
  is then large at small p, about 20% near p = 100, and decays only slowly (θ ≈ 0.1–0.25).
- **Comparison with CKRS.** The decay exponents are of the same order as the random-matrix (Conrey–Keating–Rubinstein–
  Snaith) prediction θ = 1/4 for vanishing of quadratic twists with root number +1. That analogy is suggestive only:
  this family (Hecke characters of order 12 over Q(i), indexed by λ) is not the CKRS family, and no matching
  prediction has been derived here.
- **The class law of TWC-10 survives as an amplitude law.** Higher s means more forced divisibility, a smaller
  cofactor, and a higher zero rate. The ratios are about 30 : 4 : 1 for cl at large p.

## For p = 109

U's zeros at degrees 63 and 99 are L(1, ψχ_7) = L(1, ψχ_11) = 0. That is one event: the pair are Galois conjugates.
- It sits in the most favourable class (s = 3/4), at small p, where the zero rate for 1/sl is about 19%.
- Nothing forces it, and nothing special about 109 is needed. It is a likely event given where it sits.
