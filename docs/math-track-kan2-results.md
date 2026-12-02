# KAN-2 results: hierarchical cubics keep the robustness and close most of the order gap, but do not beat quantile splines on smooth targets; the null stop wins the mean again

- **Preregistration:** `docs/math-track-kan2-prereg.md`, frozen at commit `1ddc75e`, unchanged.
- **Raw output:** `poc/results/kan2/*.json` (216 runs, fresh seeds 4-6) and `kan2_run.log`.
- **Report:** `kan2_report.md`, the frozen scorer's output (`poc/kan/score2.py`).

## Verdict by the frozen bars

| bar | prediction | result | |
|---|---|---|---|
| C1 cubic wins or ties against quantile on at least 8 of 12 smooth tasks | lean pass | 5-0-7 | **fail** |
| C2 real: beats uniform on at least 5 of 6; wins or ties against dyadic on at least 4 | pass | 5-0-1; 4-1-1 | pass |
| C3 cubic runs ending above 2x their own best: at most 2 of 54 | pass | **0 of 54** (uniform 32 of 54) | pass |
| C4 within 0.02 of the best arm on at least 12 of 18 | uncertain | 9 | **fail** |
| C5 null stop's mean regret below never-stop and one-percent | pass | **0.0077** against 0.080 and 0.080 | pass |

## What the numbers say

**The order gap is mostly closed, but quantile placement still wins half the smooth tasks.**
- Against KAN-1's hats (dyadic), cubic now wins 7-1-0 on Feynman and 3-0-1 on synthetic.
- Against quantile cubic splines it is 4-0-4 on Feynman and 1-0-3 on synthetic.
- Median best RMSE:

| family | cubic | quantile |
|---|---|---|
| Feynman | 0.0038 | 0.0034 |
| synthetic | 0.0054 | 0.0033 |

- Cubic is the best arm by S on 4 Feynman equations: I.12.2, I.15.3x, I.27.6 and I.34.8, by 0.85 in S on I.34.8. It
  loses most on S3 (smooth) and I.37.4, where placing knots at quantiles of the input is already near-optimal. There,
  greedy residual-ranked selection, which adds the five-child candidates of the current pieces, does not find a better
  layout.

**Real data: the best arm on 4 of 6, and never degrades.**
- Cubic has the best S on abalone, California, concrete and winered.
- 0 of 54 cubic runs ended above twice their own best, against 32 of 54 for uniform splines.
- Cubic had no training-loss increase (collapse event) at all. Dyadic had 4, quantile 3 and uniform 6.
- Function preservation, not the linear basis, is what made KAN-1's hats robust. The cubic basis keeps it.

**The null stop: a second clear win on the mean, after RGRE-ML-3's mixed result.**
- On the cubic runs its mean regret is 0.0077, against 0.080 for both never stopping and the one-percent rule, which
  here never fires earlier than the end.
- Its median regret is 0.0014, against 0.0002: it pays a little where stopping late is cheap to avoid the large
  losses of overfitting.

## Standing of the KAN track after two experiments

| claim | status |
|---|---|
| Function-preserving best-first refinement is robust under growth | holds in both experiments, 0 degradations in 162 hierarchical runs |
| Residual-ranked placement beats quantile placement on smooth targets | no; even split on Feynman, loses on synthetic |
| Hierarchical cubics are the best overall arm | on 9 of 18 tasks, and 4 of 6 real datasets |
| Farey placement helps generic regression | no (KAN-1) |
| Growing width by RGRE's rule helps | no (KAN-1) |
| The null-calibrated stop beats the fixed rules on mean regret | yes on KAN-1 (0.024 vs 0.060) and KAN-2 (0.0077 vs 0.080); RGRE-ML-3 lost the mean to one case and won the pairwise count 15-9 |
