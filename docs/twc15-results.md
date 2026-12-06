# TWC-15 results — the discretization law predicts zero rates on fresh primes

Pre-registration: `docs/twc15-prereg.md` (5ee169e). Evaluation: `twc15_eval.py`, log in `twc15_eval.log`.
Data: 5857 fresh primes, 200 000 < p < 500 000, computed only after the pre-registration was pushed.

## Validity checks (pre-registered)
- 40 random test primes:
  - worst integer fit of Y: relative error 5.4e−9 (needed < 1e−7);
  - smallest non-zero |S| / threshold: 7.4·10⁵ (needed > 10⁴).

## Outcome: **PASS** (M1 and M2)
| Series, class | Trials | Observed | Model E [95%] | Free-θ E | logL model | logL free |
|---|---|---|---|---|---|---|
| sl {7,11} | 1464 | 77 | 95.3 [77, 115] | 78.2 | −4.98 | −3.10 |
| 1/sl {7,11} | 1468 | 172 | 188.4 [162, 216] | 161.7 | −4.23 | −3.81 |
| cl {7,11} | 2925 | 311 | 316.5 [282, 352] | 290.2 | −3.84 | −4.52 |
| cl {2,10} | 5857 | 38 | 40.3 [28, 53] | 48.6 | −2.80 | −3.98 |
| cl {4,8} | 5857 | 30 | 25.8 [16, 36] | 28.3 | −2.95 | −2.67 |
| cl {9} | 2925 | 268 | 252.7 [222, 284] | 258.9 | −4.17 | −3.87 |
| cl {6} | 5857 | 102 | 113.4 [93, 135] | 142.2 | −3.83 | −9.53 |
| cl {3} | 2925 | 10 | 11.7 [5, 19] | 12.4 | −2.20 | −2.33 |

- **M1:** 8/8 counts fall inside the model's 95% interval (needed ≥ 7).
- **M2:** the model's summed out-of-sample logL is −29.00, against −33.82 for the free-θ fit, so the model wins.
- The model has one fitted parameter per row, against two for the free fit.

## Honest reading
- **Strongest discriminator: cl {6}.** The free power-law fit (θ = 0.11) predicts 142 zeros. The theory
  exponent (1/4, plus a (log p)^{1/4} factor) predicts 113. The observed count is 102.
- **Weakest row: sl {7,11}.** 77 sits on the lower edge of the interval, and the free fit does better on
  sl and 1/sl {7,11}. The model over-predicts the {7,11} rows not split by cl. The most likely culprits are
  the log factor (log p)^{3/2}, which comes from treating L₇ and L₁₁ as independent, or pre-asymptotic effects.
  These are flagged for follow-up, not tuned.
- **What is supported:** zero frequencies in this family follow a CKRS-type discretization law.
  - The lattice spacing is set exactly by the Gauss-sum p-power: δ ∝ p^{s−1}.
  - The density at 0 comes from unitary random-matrix theory.
  - Pair classes then decay like p^{−(1−s)}(log p)^{3/2}, and self-paired classes like p^{−(1−s)/2}(log p)^{1/4}.
- **Novelty.** The literature check (TWC-14b) found no vanishing heuristic for order-12 twists of a CM curve
  over Q(i). This appears to be the first stated and tested one, but no exhaustive search was done.

## Not done
- No prediction of the amplitudes A from first principles. They were fitted.
- The distribution of c (a Delaunay/Cohen–Lenstra-type Ш heuristic) has not been tested.
