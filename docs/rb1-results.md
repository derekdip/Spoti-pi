# RB-1 results: the rank budget

Predictions: `docs/rb1-prereg.md`, committed before the run. Code: `poc/stepanov/rb1.py` (under 1 s). Log: `rb1.log`.

## Verdicts

| id | outcome |
|---|---|
| H1 | **pass.** For all 22 partitions with at most 3 rows and \|λ\| ≤ 6, ‖p_λ‖²_G = H(λ) exactly. The polynomials were expanded symbolically, with ‖z^ν‖² = ν! |
| H2 | **pass.** (II.55) agrees with the Gelfand-Tsetlin count for all 125 U(r) weights with r ≤ 4 and λ_1 ≤ 4. The worked example has dimensions 2 and 15, as stated |
| H3 | **pass.** 0 violations in 2000 random strictly interlacing cases (k ≤ 8): every kernel row after the first is covered by a hook row at least as long |
| P1 | **pass.** The error exponents are 1/2 + ε/16, −3 − 161ε/16, 1/2 − ε/16 and 1/2 − 6ε. The word count holds with slack 21ε/16 |
| P2 | **pass.** t0 = x^{797/2 + 929ε/16}. The twist bound x^400 needs ε < 24/929 ≈ 0.0258, and the table's ε < 1/52 ≈ 0.0192 satisfies it |
| P3 | **pass.** The counterfactual is worked analytically and printed. With a word count k ≥ m^p f, the optimum keeps exponent 1/2 for every p, with n = x^{(p−1)/2} and k = x^{p−1/2}. The twist bound holds for p ≤ 5 (ε room 0.198, 0.112, 0.026 for p = 3, 4, 5) and fails at p = 6 (t0 = x^{403.5}) |
| P4 | report: with ε = 1/53, b = exp(x^ε) exceeds the polynomial loss f ϱ² ≈ x^799 only once ln x > 702, i.e. x > 10^305 (constants ignored) |

## What this says

- **The rank costs nothing in the exponent.** The four errors are x/m, xm/k, m and k/n². The rank k enters only
  in xm/k, which is made negligible (x^{−3}), and in k/n², which is paid for by enlarging the table n. The
  exponent 1/2 comes only from the balance of x/m against m. However large a rank the word count demands, n and
  k can grow to absorb it.
- **The budget is paid in sizes.** Every polynomial loss is absorbed by b = exp(x^ε). The ranks reach
  N_m ≈ m·t0 ≈ x^{399}, and the eigenvalue losses grow like f ϱ² ≈ x^{799}. The argument is effective but
  astronomically so: with ε = 1/53, b only overtakes these losses beyond about 10^305. This does not matter for
  RH, which needs only arbitrarily large x.
- **The one tight spot is the twist bound.** The bound is quoted for twists of index below x^400, while t0 needs
  x^{398.5}. A sixth power of m in the word count would break it. This is most likely because 400 is a round
  number chosen to cover the construction, not because anything is near-critical. The note is: the quoted
  Galois-cohomology bound must hold at least up to index x^{398.5+58ε}, and the m^5 in the word count (whose
  origin, the spread constant G = exp(C_G m^5 f x^ε), is not explained in the explainer) is what sets that
  index.
- **The algebraic pieces are exact.** The hook product as a Gaussian norm, the Weyl dimension used in the count,
  and "only the first row survives" all check exactly. The first kernel row is the one that carries
  a log a − a, the factorial the Gaussian size allows. All other rows cancel against hooks.
