# Applications Stage 0 #7: training order — interleave two data sources or block them? (pre-registration)

Written after a 3-case exploratory look and before the runs below. In the exploratory look:
- plain GD on two 2-D quadratics: interleaving best;
- heavy-ball momentum in the overdamped regime: blocks best, interleaving worst.

## Theory being tested
- One optimizer step on source X is a linear map P_X on the error (quadratic loss, shared minimizer).
- A schedule uses a steps on A and b on B per cycle. Convergence per cycle is ρ(product).
- The Stage 0 #5 dichotomy says:
  - if det[P_A, P_B] > 0, the evenly interleaved (Christoffel) order is the fastest;
  - if det[P_A, P_B] < 0, it is the slowest.
- **Plain GD:** P = I − ηH is symmetric, so det[P_A, P_B] ≥ 0 and interleaving is provably best.
- **Heavy-ball momentum on one curvature direction:** P = [[1 + β − ηh, −β], [1, 0]]. Two sources differ
  only in the (1,1) entry, so det[P_A, P_B] = −β·η²(h_A − h_B)² < 0.
  - The theorem applies when both normalized traces are > 2, the overdamped regime
    (1 + β − ηh)² > 4β. There, interleaving is provably the **slowest**.

## Checks
**E1 (exact, quadratic).** Compositions 2 ≤ a+b ≤ 12, brute force over all orders, 200 draws each.
- (a) Plain GD on random 2-D SPD pairs, with η making both steps contractive. Interleaving is the
  minimum-ρ order in ≥ 99% of cases.
- (b) Heavy ball, one direction, overdamped draws: β ∈ [0.5, 0.99], ηh from the overdamped range.
  Interleaving is the **maximum**-ρ order in ≥ 99% of cases.
- (c) Report only: heavy ball in the underdamped regime, and heavy ball on 2-D quadratics (4×4 maps,
  outside the theorem). Which order wins, and how often?

**E2 (effect size, quadratic).** Steps to reduce the error by 10⁶, best order versus interleaved order,
for (b). Report the median relative saving. No pass/fail; it informs the reading.

**E3 (does it carry to a neural network? decides GO).**

*Setup:*
- Realizable two-source regression. A fixed random teacher MLP labels inputs from two different input
  distributions, A (a Gaussian blob) and B (a different blob), so a shared minimizer exists.
- Student MLP 2-64-64-1 (tanh), MSE, minibatch 32, 6000 steps, 3 seeds.

*Optimizers:*
- SGD (lr 0.05);
- SGD with heavy-ball momentum β = 0.9 (lr 0.005).

*Schedules (same steps per source):*
- interleaved ABAB…;
- blocked A^k B^k with k = 25 and k = 250.

*Metric:* mean combined test loss on both sources over the last 500 steps. Averaging over a whole
cycle's phase removes "which block came last" effects.

*Predictions (from the linear theory):*
- SGD: interleaved ≤ blocked.
- Momentum: blocked ≤ interleaved.

*GO conditions (both required):*
- momentum shows blocked (some k) at least 5% better than interleaved in ≥ 2/3 seeds;
- SGD shows interleaved better than every blocked schedule in ≥ 2/3 seeds.

*Prior:* 25%. Nonlinearity, interference between sources, and momentum being underdamped in high-curvature
directions all work against it.

**E4 (literature).** Incremental-gradient and shuffling order results; momentum and data order; blocked vs
interleaved training (curriculum, continual learning). Is the momentum flip, or the commutator criterion,
stated?

## Decision
**GO iff E1(a, b) pass, E3 passes, and E4 finds no prior statement.**

Otherwise NO-GO. A quadratic-only result would be reported as a math/optimization remark.
