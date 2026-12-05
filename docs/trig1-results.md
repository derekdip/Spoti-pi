# TRIG-1 results: trig substitution against the lemniscate

Predictions: `docs/trig1-prereg.md`, committed before the run. Code: `poc/stepanov/trig1.py` (under 1 s). Log:
`trig1.log`.

**Disclosure.** The first run printed T4 as a failure. The cause was a bug in the check, not in the data: an integer
remainder was combined with a boolean by `&=`, and `True & 2 == 0` in Python. A direct listing found no Hurwitz
number that violates the predicted pattern. The line was fixed to compare explicitly and the script rerun. The first
output is kept as `trig1_buggy.log`.

| id | outcome |
|---|---|
| T1 | **pass.** At p = 3, v_3(A_n)/(3n/8) lies in [0.992, 1.012] for n = 301-401. The examples are 37, 75, 112, 150 against 37.9, 75.4, 112.9, 150.4. For sin, every valuation is 0 |
| T2 | **pass.** At p = 7, the ratio to 7n/48 lies in [0.980, 1.017]. For sin, 0 |
| T3 | **pass, more strongly than predicted.** At the split prime 5, v_5(A_n) = 0 for every n checked: no gain at all |
| T4 | **pass (after the fix).** Bernoulli side: 3 divides every denominator, and 7 divides it exactly when 6 \| n (von Staudt-Clausen), for all 100 even n ≤ 200. Hurwitz side: all 50 nonzero E_n have n ≡ 0 mod 4; their odd denominators are exactly the products of the split primes p with (p − 1) \| n; 3 and 7 never occur. Examples: E_4 = 1/10, E_8 = 3/10, E_12 = 567/130, against B_4 = 1/30, B_8 = 1/30, B_12 = 691/2730 |

## What this says

- **The trig substitution has no divisibility at all.** sin's Taylor coefficients are ±1/n!, so n!·coefficient
  is ±1.
- **One more power in the integrand changes everything at the inert primes.** Going from √(1 − t²) to
  √(1 − t⁴), the lemniscate numbers gain at the height-two rate n·p/(p² − 1), to within 2%. At the split prime
  they gain nothing.
- **The Weierstrass functions show the same split, in reverse.** 1/sin² has every small prime in its
  denominators (von Staudt-Clausen). 1/sl² = ℘ keeps the inert primes out of its denominators entirely, and
  admits only the split ones (Hurwitz, 1899).
- **Conclusion.** Trig substitution is the height-one, genus-0 case. It cannot produce the a·p/(p² − 1) gain the
  argument needs: that gain exists only where the curve's formal group has height two, which is at the inert
  primes of a CM elliptic curve. The argument's kernels are higher-rank versions of exactly this. They also need
  the Gaussian size the lemniscate lacks (SRCH-1, HTH-1).
