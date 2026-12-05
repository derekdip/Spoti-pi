# B4-1: reproducing the twisted example of hypothesis (B) (Rubinstein §III.12.9). Predictions (before the code runs)

## The object

- **The setting.** ℓ ≡ 3 mod 4 is an inert prime, q = ℓ², and c ∈ Z[i] satisfies c^{(q−1)/4} ≡ −1 mod ℓ. The
  curve is Y² = X³ − cX, with Weierstrass functions σ_c, ℘_c (g2 = 4c, g3 = 0) and t = −2℘_c/℘_c′.
- **The series.** m(z) = log(σ_c(z)/t(z)) and β̃(z, w) = m(z+w) − m(z) − m(w). The series β(X0, X1) keeps the
  monomials X0^a X1^b of β̃ with a − ℓb ≡ 0 mod (q − 1).
- **Hypothesis (B4).** exp(Δ1 β) and exp(Δ2 β), written in the coordinates of the height-two logarithm
  L+(X) = Σ_e X^{q^e}/ℓ^e, have ℓ-integral coefficients.
- **Computation.** From the lemniscate sine: z̃ = c^{1/4} z, and m(z) = M(z̃) + log sl′(z̃) with M = log(σ/sl). In
  exact Gaussian-rational arithmetic, m″(z) = Σ μ_k c^{k+1} z^{4k+2}, with μ_k rational.

## Checks

| id | check | prediction |
|---|---|---|
| E1 | the explainer's one-variable test (Remark 2): for ℓ = 3, c = −i, the series of m″ restricted to degrees ≡ ℓ−1 mod (q−1), composed with L+, is ℓ-integral up to degree N = 170. This is the coefficient of X^N Y W in exp(Δ1 β)∘L | pass |
| E2 | the same for ℓ = 7, c = −1−i, N ≤ 150 | pass |
| E3 | controls: with c = 1, or with the alternating logarithm L− and the good c, the test fails first at N = 10 (ℓ = 3) and N = 54 (ℓ = 7), as the explainer reports | pass |
| E4 | full three-variable (B4): for ℓ = 3, c = −i, every coefficient of exp(Δ1 β)∘L+ and exp(Δ2 β)∘L+ up to total degree 20 is 3-integral | pass |
| E5 | control for E4: with c = 1, some coefficient up to total degree 20 is not 3-integral | pass |
| E6 | a case the explainer does not report: ℓ = 11, c = −i (c^30 = −1), one-variable test up to N = 250 | pass (uncertain only because it is untested) |

A failure of E1-E5 would mean either an error in this reproduction or a discrepancy with the explainer. Both outcomes
are reported as found.
