# KAN-2: hierarchical cubic B-splines with function-preserving best-first refinement. Preregistration (frozen before the scored seeds run)

## Why

KAN-1 (`docs/math-track-kan1-results.md`) left two facts and one gap.

1. **Facts:**
   - function-preserving best-first refinement was robust under growth on real data, where least-squares grid
     extension was not: runs ending above twice their own best were 0 of 54 for dyadic hats against 27 of 54 for
     uniform splines;
   - the null-calibrated stop cut mean regret 2.5x.
2. **Gap:** piecewise-linear hats lost all 12 smooth tasks to cubic splines. That is an order gap (O(h^2) against
   O(h^4)), and the KAN-1 preregistration named the remedy: a higher-order hierarchical basis.

KAN-2 tests that remedy.

## The new arm

`cubic` (`poc/kan/kan2.py`):
- **Basis per edge:** a slope plus an active set of cardinal cubic B-splines B_{j,k}(u) = beta3((u - k h_j)/h_j),
  h_j = 2^-(j+1), limited to those meeting (0, 1).
- **Candidates:** initially level 0 (k = -1..3). Refining an active spline offers its five two-scale children.
- **Everything else is kan.run_hats unchanged:**
  - candidates scored by the share of the training residual their tangent explains;
  - the top ones added at coefficient zero, so the function is unchanged at the moment of growth;
  - the same training schedule (600 steps at lr 1e-2, then 300 at 3e-3 per stage) and the same budgets;
  - the same null statistics recorded at every stage.
- **Tests** (`test_kan2.py`), all pass: the two-scale relation; one full level reproduces a cubic (residual 1e-15);
  tangents equal finite differences; adding a spline leaves the output unchanged.

## Design

- **Arms:**
  - `uniform`, `quantile`, `dyadic`: KAN-1's code, unchanged;
  - `cubic`: new.
- **Tasks:** KAN-1's 18. **Budgets:** KAN-1's 8. **Score:** KAN-1's S and its 0.02 margin.
- **Seeds:** fresh split seeds 4, 5, 6, because KAN-1's seeds 1-3 informed this design. All arms are rerun on them.

## The declared pilot (seed 0: S1, Feynman I.12.2, California; cubic only; excluded from every bar)

Test RMSE at the eight budgets:

| task | cubic | quantile (KAN-1 pilot) | uniform (KAN-1 pilot) |
|---|---|---|---|
| I.12.2 | best 0.0020, final 0.0031 | best 0.0071 | best 0.0031, final 0.10 |
| California | best 0.524, final 0.632 | best 0.529, final 0.879 | final 131 |
| S1 | final 0.0042 | final 0.0046 | final 0.0051 |

Cubic runs cost 3-5x a hat run, because each refinement offers five children. Nothing was changed after the pilot.

## Bars (frozen; scorer `poc/kan/score2.py`)

| bar | statement | prediction |
|---|---|---|
| C1 | cubic wins or ties against quantile on at least 8 of the 12 smooth tasks (4 synthetic, 8 Feynman) | lean pass |
| C2 | on the 6 real datasets, cubic beats uniform on at least 5 and wins or ties against dyadic on at least 4 | pass |
| C3 | cubic runs ending above twice their own best test RMSE: at most 2 of 54 | pass |
| C4 | cubic's S is within 0.02 of the best arm's on at least 12 of 18 tasks | uncertain |
| C5 | on the cubic runs, the null stop's mean regret is below never stopping and below the one-percent rule (a third procedure) | pass |

## What each outcome would mean

- **C1 and C3 both hold:** hierarchical refinement closes the order gap without losing its robustness. That is the
  combination KAN grid adaptation lacks.
- **C1 holds, C3 fails:** the robustness came from the linear basis, not from function preservation.
- **C1 fails:** residual-ranked selection costs more than it gains against quantile placement on smooth targets.
- **C5 holds:** the null stop has transferred to three procedures.
