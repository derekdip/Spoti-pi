# MIN-1: does a linked second-site derivative cut the gain to the ramp? Predictions (light, exact; before the code runs)

## Object

- **The series.** The twisted β of B4-1, with ℓ = 3 and c = −i. Its monomials are x^a y^b with a − 3b ≡ 0 mod 8, so
  site 0 (x) and site 1 (y) are linked at scale ℓ.
- **The quantity.** V±(a, b) = v_3(∂_x^a ∂_y^b exp(±β)(0)) = v_3(a! b! [x^a y^b] exp(±β)), for b ≤ 8 and a ≤ 160.
  These are exact Gaussian rationals.

## Candidates

- **(F) full gain, as if site 1 cost nothing:** γa with γ = 3/8.
- **(R) the ramp of (I.19)/(II.47), with weight w = b at the linked site:** Σ_{h odd} (a/3^h − b)_+.

## Predictions

| id | statement | prediction |
|---|---|---|
| M1 | for b ≥ 1, V(a, b) lies below the full gain γa, by an amount that grows with b | lean pass |
| M2 | V(a, b) ≥ R(a, b) − C·(log_3 a + 1)·(b + 1) for a small constant C ≤ 2, i.e. the ramp is a lower bound up to logarithmic digit losses, as in the loss terms of (III.84) | uncertain |
| M3 | the shortfall γa − V(a, b), averaged over a in [80, 160], grows roughly linearly in b with slope near 1 per linked derivative at h = 1 (the ramp predicts a slope of 1 + (1 if a/27 > b) + …, so between 1 and 2 here) | uncertain |

This is exploratory and descriptive. The explainer's tests of Theorem J on this β are listed as not done (Remark (3)
after Proposition Le22), so any agreement or disagreement is new information. Neither outcome is a check of the
proof.
