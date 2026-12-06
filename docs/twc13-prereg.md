# TWC-13 pre-registration — Tunnell-type screen over Q(√3)

Written and committed **before** the screen is run against the zero labels. The counting code
(`poc/stepanov/twc13_hilbert.py`) was checked only against brute force (12/12 agree). No labels were used.

## Motivation
TWC-12 found c = |N_{Q(√3)/Q}(γ)| on 1122/1122 primes, and the j ↔ j′ pairing is Galois over Q(√3).
A diagonal ternary theta screen over **Q** found nothing. If a Tunnell/Waldspurger-type criterion exists,
the norm structure suggests it lives in half-integral weight Hilbert modular forms over F = Q(√3).
Honest prior: this is a long shot. Waldspurger concerns *quadratic* twists, while our χ_j have order 12.
I expect a null.

## Setup (fixed)
- **Field and generator.**
  - O_F = Z[√3], ε = 2+√3 (totally positive).
  - For each p ≡ 1 mod 12, ν is the totally positive generator of a prime above p with 1 ≤ ν/ν′ < ε.
  - Because the coefficient set is closed under ×ε and conjugation, one canonical ν suffices:
    r_Q(εν) = r_{εQ}(ν), and r_Q(ε²ν) = r_Q(ν).
- **Coefficients (14):**
  - n·u for n ∈ {1,2,3,4,6} and u ∈ {1, ε};
  - n·s·u for n ∈ {1,2}, u ∈ {1, ε}, and s = 3−√3.
- **Forms:** all 560 diagonal ternary forms a₁x² + a₂y² + a₃z² over O_F built from these coefficients.
- **Features:** r_Q(mν) for m ∈ {1, 2, 3, 4, s}, giving 2800 features per prime.
- **Targets:** the same 7 zero patterns as TWC-12:
  - sl{7,11}, 1/sl{7,11}, cl{7,11}, cl{9}, cl{6}, cl{2,10}, cl{4,8};
  - labels come from twc11_zeros_*.json.
- **Primes:** train on p < 30 000; test on 30 000 ≤ p < 60 000.
- **Rule families:**
  - (a) zero ⇔ f = 0, for a single feature;
  - (b) zero ⇔ f₁ = κ·f₂, for any two features (cross-slot allowed), with κ a ratio from {1,2,3,4,6,8}.

## Decision criteria
- **Candidate:** a rule that is exact on every training prime.
- **Success:** a candidate with ≤ 1 test error for a target that has ≥ 5 test zeros.
- **Partial:** candidates that are exact on train but fail the test. I will report how many, as
  overfitting evidence, and not as a result.
- **Prediction:** NULL, meaning no successful rule for any target.
