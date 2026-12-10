# Applications Stage 0 #7: training order — report. Verdict: NO-GO (holds on quadratics, reversed in a real network)

- Pre-registration: `docs/app-stage0-training-order-prereg.md` (4b08c64).
- Code and logs in `poc/trainorder/`:
  - `e1_quadratic.py`;
  - `e3_nn.py` and `e3_nn.json`;
  - post-hoc: `e1a_posthoc.py`, `e3_sgd_posthoc.py`.

## E1 (exact, quadratic)
**(a) Plain GD: FAIL as written.** Interleaving was fastest in only 87.1% of 13 200 cases (needed ≥ 99%).
- The cause is a scope error in my pre-registration. The symmetric-commutator argument needs
  P = I − ηH to be **positive definite** (η·λ_max < 1), so that the normalized traces exceed 2. But I sampled
  η up to 1.9/λ_max.
- **Post-hoc split:**
  - PD steps: 13 200/13 200 (100%).
  - Indefinite steps (1 < ηλ_max < 1.9): 69.9%.

**(b) Heavy ball, overdamped: PASS.** Interleaving is the **slowest** order in 13 200/13 200 cases. This is the
predicted flip.

**(c) Report only.**
- Underdamped heavy ball: interleaving is the fastest in 72%, the slowest in 21%, and neither in 6%.
- Heavy ball on 2-D quadratics (4×4 maps, outside the theorem): interleaving is the fastest in 78%.

## E2 effect size (heavy ball, overdamped)
The best order saves a median **0.13%** of steps versus interleaving: 90th percentile 1.1%, max 4.1% at (4,4).
The flip is real but tiny.

## E3 neural network: FAIL (decides NO-GO)
Mean combined test loss over the last 500 steps:

| Seed | Momentum, interleaved | Blocked k=25 | Blocked k=250 |
|---|---|---|---|
| 0 | **0.0033** | 0.182 | 0.0137 |
| 1 | **0.0040** | 0.112 | 0.0358 |
| 2 | **0.0049** | 0.0150 | 0.0365 |

- Under momentum, interleaving wins by 3× to 50×, the **opposite** of the linear prediction.
- The pre-registered SGD learning rate (0.05) diverged on all seeds, which is a fail as written.
- Post-hoc rerun at lr 0.005: interleaving was best on 2/3 seeds.

## E4 literature
Ordering for incremental gradient on quadratics is a studied topic:
- [Gürbüzbalaban et al.](https://www.arxiv.org/pdf/1510.08560), random reshuffling;
- [arXiv 1806.10077](https://arxiv.org/pdf/1806.10077);
- [arXiv 2102.09718](https://arxiv.org/pdf/2102.09718), which notes that for quadratics, well-chosen orders
  (e.g. FlipFlop) beat random ones;
- [arXiv 2007.03509](https://arxiv.org/pdf/2007.03509);
- [arXiv 2305.19259](https://arxiv.org/pdf/2305.19259).

No statement of the momentum flip or of a commutator criterion was found. That point is moot given E3.

## Reading
- In real training the effect that dominates is interference between sources. A block drags the network
  toward one source, and momentum amplifies that drift.
- The linear-map theory captures only the asymptotic rate at a shared minimizer. There the flip exists but is
  worth about 0.1%.
- Worth keeping as a remark: with heavy-ball momentum in the overdamped regime, even interleaving is
  provably the slowest order on quadratics. It does not matter in practice.
