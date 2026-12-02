# KAN-1: residual-driven hierarchical refinement for Kolmogorov-Arnold networks. Preregistration (frozen before the scored seeds run)

## Question

KAN grid adaptation today moves knots: to quantiles of the activations (pykan; the ICML 2026 systematic study), by
curvature (Rigas et al. 2026), or by histograms. The systematic study found that moving knots can collapse training
and needs a revert guard. This experiment tests the alternative built from this repository's own pieces:

1. **Hierarchical hats refined best-first by residual share.** This is the Farey-Schauder decoder's refinement, and the
   hierarchical-surplus refinement of adaptive sparse grids. Candidates are the children of present hats. Each is scored
   by the share of the training residual its tangent explains (RGRE's diagnosis), and the top ones are added with
   coefficient zero, so the network's function is unchanged at the moment of growth.
2. **Where to split:** at midpoints (dyadic), at mediants (Farey), or both offered and chosen by the score (mixed).
3. **Grow or refine** (RGRE's abstention). A hidden node is added, function-preservingly, when the residual has structure
   that no candidate's span holds.
4. **When to stop:** the RGRE-ML-3 null rule, read off afterwards from statistics recorded at every stage.

## Design

- **Code:** `poc/kan/kan.py` (model, arms), `tasks.py`, `run.py`, `score.py` (this scorer is frozen with this
  document), and `test_kan.py`.
- **Tests:** `test_kan.py` checks that candidate tangents equal finite differences, that adding a hat or a hidden node
  leaves the output unchanged, the exact Farey mediants, and the spline grid-extension transfer. All pass.
- **Network:** [d, 5, 1], or starting at [d, 2, 1] for `full`. Every edge carries a slope plus a basis on [0, 1]; hidden
  inputs are sigmoid(h).
- **Training:** full-batch Adam, 600 steps at lr 1e-2 for the initial model, then 300 steps at lr 3e-3 after each
  refinement stage. This is identical for every arm.
- **Budget:** trainable basis and slope coefficients, at 5, 6, 8, 11, 15, 21, 29, 37 per edge of the width-5 network
  (eight stages). Node biases are excluded.
- **Arms:**
  - `uniform`: cubic B-splines on a uniform grid, extended by least-squares refit (pykan-style; not pykan itself);
  - `quantile`: the same with knots at quantiles of each edge input, plus the study's revert guard;
  - `dyadic`, `farey`, `mixed`: hierarchical hats refined best-first, with the three split rules above;
  - `full`: mixed refinement plus growth. Growth happens when q_top exceeds all 19 shuffles and q_perp > 0.5834
    (RGRE's frozen threshold), up to width 10.
- **Tasks (18):**
  - four synthetic: rational kinks at 1/3 and 2/5; the same kinks at 1/pi and sqrt 2 - 1 as the control; smooth;
    and inputs concentrated by Beta(8, 8) with a sharp tanh step;
  - eight AI Feynman equations, with their published sampling ranges: I.6.2, I.12.2, I.15.3x, I.18.4, I.27.6, I.34.8,
    I.37.4, I.40.1;
  - the six real datasets of RGRE-ML-2, with their splits. Train is capped at 4000 rows and test at 3000.
  - Synthetic and Feynman tasks use 2000 train and 2000 test rows. Targets are z-scored on train.
- **Seeds:** split seeds 1, 2, 3 are scored. Seed 0 is the pilot.

## The declared pilot (seed 0; S1, Feynman I.12.2, California; excluded from every bar)

It changed the design in three ways, all applied before freezing:

1. **Pure Farey lost to dyadic on S1** (0.017 vs 0.006 at the largest budget), the task built for it. A 1D check
   (greedy least squares) explains it. Farey fits kinks at simple rationals exactly with 5 hats, where dyadic needs about
   20. It is 2-10x worse on smooth functions and near endpoints, because mediant splits near 0 and 1 are lopsided. So
   the `mixed` arm was added: offer both split points and let the residual score choose.
2. **Learning rate after refinement lowered from 1e-2 to 3e-3** for every arm. The first pilot showed training-loss
   increases after Adam restarts at 1e-2.
3. **Growth now requires structure (q_top above every shuffle)** besides a high q_perp. In the first pilot, growth on
   q_perp alone grew California to width 10: pure noise also has high q_perp.

The pilot after these changes:
- uniform splines blew up on California at the largest grid (test RMSE 131);
- the hat arms ended at 0.59-0.69;
- `full` grew on the synthetic tasks and did worse there.

## Score

Per (task, arm), S is the mean over seeds of the mean over the eight budgets of ln(min(test RMSE, 10)). A beats B on a
task when S_A < S_B - 0.02, about 2% in RMSE; within 0.02 is a tie.

## Bars (frozen)

| bar | statement | prediction |
|---|---|---|
| B1 | hat arms' training collapse events (train MSE up more than 10% after a stage) are at most 2% of their stages, and fewer than the spline arms' (quantile counted before its guard) | pass |
| B2 | dyadic beats uniform on at least 10 of 18 tasks | uncertain; lean pass, driven by robustness at large budgets on real data. Cubic splines should win the smooth tasks at small budgets (hats are piecewise linear, O(h^2) against O(h^4)) |
| B3a | farey beats dyadic on S1 (the rational-kink task) | **fail** (pilot) |
| B3b | dyadic beats farey on at least 12 of 18 | pass |
| B4a | mixed wins or ties against dyadic on at least 12 of 18 | uncertain; lean fail (pilot: mixed ahead on California, behind on S1 and I.12.2) |
| B4b | mixed beats farey on at least 12 of 18 | pass |
| B5 | full beats mixed on at least 10 of 18 | fail (pilot) |
| B6 | the null stop's mean regret, over dyadic, farey and mixed runs, is below never stopping and below the one-percent rule (regret = test RMSE at the stop minus the curve's minimum) | pass |

Also reported:
- per-family wins (synthetic, Feynman, real);
- runs ending above twice their own best;
- the best RMSE over budgets per arm;
- the full table of S.

## What each outcome would mean

- **B1 holds:** function-preserving refinement removes the collapse failure that knot adaptation has. This is the
  claim most specific to this approach.
- **B2 holds:** residual-driven hierarchical refinement is worth using in KANs at equal size. If it fails only on smooth
  tasks, the remedy is a higher-order hierarchical basis (quadratic or cubic hierarchical splines), not a different
  placement.
- **B3 and B4:** whether the Farey idea has any role. A pass on B4a with a fail on B3a means the mediant is useful only
  as one of the candidates.
- **B5:** whether RGRE's grow-or-refine rule transfers to network width.
- **B6:** whether the repository's stopping rule transfers to a new procedure, after its "Half" result in RGRE-ML-3.
