# MIN-1 results: the linked-derivative cost in the twisted example

Predictions: `docs/min1-prereg.md` (572a98f), committed before the code ran. Code: `poc/stepanov/min1.py` (under 1 s),
log `min1.log`, data `min1.json`. Post-hoc additions, not in the prereg: `min1_posthoc.py` / `min1_posthoc.log`.

## What was measured

For ℓ = 3 and c = −i, the twisted β has 160 monomials with a ≤ 160 and b ≤ 8. All of them satisfy a ≡ 3b mod 8. For
each coefficient of exp(±β), V(a, b) = v_3(a! b! coefficient) is compared with:

- the full gain 3a/8 = Σ_{h odd} a/3^h, and
- the ramp R = Σ_{h odd} (a/3^h − b)_+.

The two signs give different coefficients (21 of 160 are negatives of each other, 139 are unrelated) but identical
valuations.

| b | mean shortfall 3a/8 − V, a in [80, 160] | largest shortfall | (a, V, ramp) at the largest a |
|---|---|---|---|
| 1 | 1.12 | 1.12 | (155, 57, 55.4) |
| 2 | 2.25 | 2.25 | (158, 57, 54.5) |
| 3 | 2.38 | 2.38 | (153, 55, 50.7) |
| 4 | 3.10 | 3.50 | (156, 55, 49.8) |
| 5 | 4.22 | 4.62 | (159, 55, 48.9) |
| 6 | 4.05 | 4.75 | (154, 55, 45.3) |
| 7 | 4.67 | 5.88 | (157, 57, 45.3) |
| 8 | 5.82 | 7.00 | (160, 56, 45.3) |

## Verdicts

| id | prediction | outcome |
|---|---|---|
| M1 | V lies below 3a/8 for b ≥ 1, by an amount that grows with b (lean pass) | **pass.** No coefficient reaches the full gain. The mean shortfall rises from 1.1 to 5.8 over b = 1-8. It is not strictly monotone (b = 6 sits slightly below b = 5) |
| M2 | ramp minus a logarithmic loss with C ≤ 2 is a lower bound (uncertain) | **pass, more strongly than predicted.** V ≥ R holds for every one of the 160 coefficients with no loss term (C = 0) |
| M3 | the shortfall's slope in b is between 1 and 2 per linked derivative (uncertain) | **fail as written.** The slope is about 0.65 per derivative (least-squares on the means is roughly 0.6-0.7) |

## Post-hoc: the product-vanishing lemma

Checked symbolically for C = 1-4 generic 2×2 minors det(X_i + s b, Y_i + t b) sharing the direction b. Every
monomial s^j t^k in the product has j + k ≤ C, and this bound is attained. So C minors absorb at most C hits in a
linked direction, which is the lemma of §6.4 behind (II.46).

## What this says

- **The linked site has a real cost.** Each derivative at the linked site lowers the 3-adic gain below the full rate
  3a/8, and the cost grows with the number of such derivatives. This is the mechanism that turns a/p^h into a
  ramp, and so produces the "−1" in M = a(log a − 1 − γ + L′/L − log w). It is visible already in the explicit
  (B) factor, before any minors enter.
- **The ramp is a safe but loose worst case here.** It charges b per odd scale, and charges the whole a/27 term
  as soon as a/27 < b. The actual β loses about 2/3 of a unit per linked derivative, only at the first scale. The
  proof only needs a lower bound, so this slack is not a problem for the argument. It does mean the "−1" in the
  linear term is a property of the bound the method can prove, not something this example saturates.
- **Scope.** This measures exp(β) alone. The proof's count (II.47) applies to the full kernel U(g(Z))·exp(±β) with
  products of minors. HTH-1 showed that a rank-1 theta cannot supply U, so there is no explicit full kernel to
  test. The minor lemma itself is confirmed exactly.
