# Applications Stage 0 #3: spectral test — report. Verdict: NO-GO

- Pre-registration: `docs/app-stage0-spectral-prereg.md` (ffb4379).
- Code: `poc/app/stage0_spectral.py`. It uses fpylll LLL plus exact enumeration.
- Log and data: `stage0_spectral.log`, `stage0_spectral.json`. Runtime is about 30 s.

## C0 validation: PASS
- 0/500 mismatches against brute force.
- MINSTD: ν₂² = 282 475 250, as expected.

## C1 low-degree recurrence rules: FAIL (as predicted)
S is the score min_{2≤t≤8} f_t; higher is better.

| m | golden round(m/φ) | plastic round(m/θ) | plastic root of x³−x−1 | best of 10⁴ random |
|---|---|---|---|---|
| 2³¹−1 | 0.526 | 0.364 | **0.007** | 0.676 |
| 2⁶¹−1 | 0.327 | 0.216 | **0.000** | 0.689 |

- The root of x³ − x − 1 collapses at t = 4, exactly as predicted: (1, 1, 0, −1) is a dual vector.
  - Its f₃ (0.753 and 0.832) is good, which is the "plastic lattice is near-optimal" effect from before.
  - But it is useless for a generator, which needs all t ≤ 8.
- round(m·x) only controls t = 2.
- x³ − x² − x − 1 has no roots mod either prime.
- None of the rule multipliers is a primitive root anyway, so none gives a full period.

## C2 degree-8 number-field roots: FAIL

| m | random best / median / p99 | deg-8 roots best / median / p99 |
|---|---|---|
| 2³¹−1 | 0.676 / 0.410 / 0.613 | 0.655 / 0.295 / 0.635 |
| 2⁶¹−1 | 0.689 / 0.407 / 0.620 | 0.686 / 0.326 / 0.631 |

- The best is not better (it is −0.02 and −0.003; the threshold was +0.02), and the median is clearly worse.
- **Post-hoc, not tested:** the 99th percentile is slightly higher for the roots. The structure fattens
  both tails rather than shifting the distribution.

## Context
- Published good multipliers (L'Ecuyer 1999; Steele & Vigna 2021) come from searches far larger than 10⁴.
  Each spectral evaluation here takes about 1 ms, so search is cheap.
- A structured family would need to beat search per unit of cost, and it does not.

## Conclusion
- Recurrence and number-field structure gives excellent lattices in exactly one dimension (the degree) and
  a catastrophe in the next.
- That is the right property for a fixed-dimension lattice rule, and the wrong one for a generator, which
  must be good in every dimension up to 8.
- **Stop this line.**
