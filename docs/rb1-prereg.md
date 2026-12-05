# RB-1: the rank budget of the Alpöge-Claude argument. Predictions (light and exact; before the code runs)

## Sources

All from Rubinstein's explainer:

- Part II §6.6-6.7: dimensions, the mass ratio (II.55)-(II.57), and the linear term.
- Part III §III.4: the hook product, (III.59)-(III.61) and (III.66)-(III.70).
- The parameter table of §III.10: m = x^{1/2−ε/16}, k = x^{9/2+10ε}, n = x^{2+8ε}, f = 2n, r = k + m − 1, b = exp(x^ε),
  and t0 ≍ x^{797/2+929ε/16}, from r + t0 = 8fr + 4 + ⌈x^377⌉·n_W with n_W ≈ 8·10^8 · r f² k³ x^{2ε}/m.
- The error table of §III.11: x/m, xm/k, m, k/n².
- The word count: k ≥ 8 C_G m^5 f x^ε.
- The twist-index bound (II.63), which is supplied only for twists of index below x^400.

## Checks

| id | check | prediction |
|---|---|---|
| H1 | Gaussian norm of p_λ(X) = Π det(X_{1:i,1:i})^{λ_i−λ_{i+1}} equals the hook product H(λ), exactly, for every partition with at most 3 rows and \|λ\| ≤ 6 | pass |
| H2 | the dimension formula D_r(z) of (II.55) equals the number of Gelfand-Tsetlin patterns for every U(r) weight with r ≤ 4 and λ_1 ≤ 4; also the worked example u = (3, 1), w = (5, 3, 0) has dimensions 2 and 15 | pass |
| H3 | "only the first row survives" (III.69)-(III.70): for 2000 random strictly interlacing data with k up to 8, R_i ≥ ν_{i+1} and Σ_{i≥2} h(ν_i) ≤ Σ_{i<k} log R_i! | pass |
| P1 | the four error exponents of the table follow from the parameter sizes: 1/2 + ε/16, −3 − 161ε/16, 1/2 − ε/16, 1/2 − 6ε; the word count holds with exponent slack 21ε/16 | pass |
| P2 | t0 has exponent 797/2 + 929ε/16, and the twist bound t0 ≤ x^400 then forces ε < 24/929 ≈ 0.026. The table's condition ε < 1/52 satisfies this | pass |
| P3 | counterfactual: if the word count were k ≥ m^p f instead of m^5 f, the exponent 1/2 is unchanged for every p (n and k simply grow). But the twist-index bound x^400 fails at p = 6. So the rank budget has almost no room under the quoted twist bound | lean pass. This is our own derivation, using the same structure of n_W |
| P4 | unscored: the smallest x for which b = exp(x^ε) exceeds the polynomial loss f ϱ² of the eigenvalue bound (III.65), for ε = 1/53, ignoring constants. This is an illustration of how large x must be, not a threshold of the theorem | report |
