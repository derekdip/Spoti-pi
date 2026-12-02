# KAN-1 results: hierarchical hats lose to cubic splines on smooth targets and win on real data; Farey placement and growth fail; the null stop transfers

- **Preregistration:** `docs/math-track-kan1-prereg.md`, frozen at commit `5013fb8`, unchanged.
- **Raw output:** `poc/results/kan1/*.json` (324 runs, seeds 1-3) and `kan1_run.log`.
- **Report:** `kan1_report.md`, the frozen scorer's output (`poc/kan/score.py`).

## Verdict by the frozen bars

| bar | prediction | result | |
|---|---|---|---|
| B1 hat collapse events at most 2% and fewer than the splines' | pass | 20 of 1728 (1.2%) against the splines' 9 | **fail** |
| B2 dyadic beats uniform on at least 10 of 18 | lean pass | 9 wins, 9 losses | **fail** (by one task) |
| B3a farey beats dyadic on S1 | fail | farey worse by 0.42 in S | fail, as predicted |
| B3b dyadic beats farey on at least 12 of 18 | pass | 16 | pass |
| B4a mixed wins or ties against dyadic on at least 12 of 18 | lean fail | 5 | fail, as predicted |
| B4b mixed beats farey on at least 12 of 18 | pass | 15 | pass |
| B5 full beats mixed on at least 10 of 18 | fail | 1 | fail, as predicted |
| B6 null stop below never-stop and the one-percent rule in mean regret | pass | 0.024 against 0.063 and 0.060 | **pass** |

## What the numbers say

**Smooth targets: cubic splines win, and the reason was named in advance.**
- On all 8 Feynman equations and all 4 synthetic tasks, quantile cubic splines have the best S. Dyadic hats lose to them
  on 12 of 12.
- The median best RMSE is 0.003 for the splines and 0.010-0.011 for dyadic hats. Hats are piecewise linear, so their
  error falls as O(h^2) against O(h^4) for cubics.
- Placement cannot fix an order gap. The preregistration named the remedy for exactly this case: a higher-order
  hierarchical basis.

**Real data: the hat arms win, through robustness.**

| comparison on the 6 real datasets | result |
|---|---|
| dyadic vs uniform | 6-0-0 |
| dyadic vs quantile | 5-0-1 |
| mixed vs dyadic | 4-0-2 |

- The best arm by S is a hat arm on 5 of 6 datasets: mixed on abalone, California and winered; full on diabetes;
  dyadic on mpg. Quantile is best on concrete.
- The mechanism shows in a secondary count that was not a bar: runs whose final test RMSE is more than twice their own
  best. That happened to the uniform splines in 27 of 54 runs and to quantile in 2. It happened to the hat arms in 0
  (dyadic, farey, mixed) and 1 (full).
- Grid extension by least-squares refit overfits badly as the grid grows, while function-preserving hat refinement
  degrades gracefully.
- B1 counted training-loss increases, not this. On that measure dyadic and farey had 1 event each, but mixed had 8
  and full 10, so the bar failed. The learning-rate restarts after many small additions are the likely cause; this
  was not tested.

**Farey placement has no role in these tasks.**
- Pure farey loses to dyadic on 16 of 18 tasks, including S1, whose kinks sit exactly at 1/3 and 2/5.
- Mixed recovers most of the loss (it beats farey 15-1-2) but still trails dyadic 4-1-13.
- The 1D pilot check explains it. Mediant splits are lopsided near 0 and 1, and a kink at a simple rational is one
  feature among many that the network's edges must represent.

**Grow-or-refine does not transfer to network width.** full beats mixed on 1 task, ties 6, and loses 11. Starting at
width 2 and adding nodes costs more than it gains at these budgets.

**The stopping rule transfers.** This is the result worth keeping.

| rule | mean regret | median regret | stop at the hindsight best |
|---|---|---|---|
| null (M = 19) | **0.024** | 0.0023 | 21% |
| one percent | 0.060 | 0.0006 | 35% |
| never stop | 0.063 | 0.0005 | 36% |

- The null rule gives up a little on the median, where stopping late is cheap, to avoid the large losses of
  overfitting, where stopping late is expensive.
- In RGRE-ML-3 the same rule lost the mean bar to the one-percent rule because of a single case. Here, on a different
  growth procedure, a different model class and 162 runs, it wins the mean by 2.5x.

## What carries forward

1. **The null-calibrated stop** now has positive evidence on two procedures. It is the most transferable piece of the
   repository's ML work.
2. **Function-preserving hierarchical refinement is robust under growth** in a way least-squares grid extension is not.
   That is a reason to keep it, and to fix its order: hierarchical cubic or quadratic hats, refined the same way.
3. **The Farey placement stops here** for generic regression. Its advantage is real only when the target's kinks lie
   at simple rationals by construction, as in the stable norm itself.
