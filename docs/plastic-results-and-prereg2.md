# Plastic lattice — results of pre-registration 1, corrected model, and pre-registration 2

## Results of `docs/plastic-prereg.md` (8f8729d): all four **FAIL as written**
Code: `poc/app/plastic_eval.py`; log: `plastic_eval.log`. 86 plastic n values with 2.5·10⁴ < n < 10¹⁵.
- **P1:** 64/86 agree within 2×, against 95% required.
- **P2:** the first ρ₁₂/n < 1/30 is at 1.7·10⁵, outside the window; ρ₁₃ crosses at 2.3·10⁵, also outside.
- **P3:** 10 and 7 violations.
- **P4:** n²e²₁₂ grew only 1.1×.

**What held.** For n ≳ 3·10⁸, ρ₁₂/n = **1/141.5** almost exactly, with rare deeper dips (1/186 … 1/5225).
The lattice is permanently stuck at 1/a for the partial quotient a = 141, so its long-run behaviour is the
predicted one.

## Two errors, diagnosed after seeing the data
1. **Mislabelled numbers.** The pre-registration quoted numerators (15 629; 2 210 712) as denominators.
   The convergent pair is q = 48 131, Q = 6 808 099. The evaluation code was correct.
2. **A missing term.** Exactly, h₀ = n(qθ − p) + q·e_m, where e_m = u_{m+1} − θu_m. For plastic,
   e_m ≈ 1.75·θ^{−m/2}·cos(2π·0.388·m + ψ). This uses |θ₂| = θ^{−1/2} for a unit with complex conjugates
   (θ₂ is the complex conjugate root).
   - **Corrected model:** a convergent (q, Q) controls the lattice only once n/Q dominates q·|e_m|, that is
     once n^{3/2} ≳ 1.75·q·Q. Then ρ/n → q/Q ≈ 1/a.
   - Before that point ρ/n ≈ 1.75·q²/n^{3/2}.
   - Near-cancellations of the two terms give the sporadic deep dips.
   - For (48 131, 6 808 099), the onset is about 7·10⁷ and the floor about 3·10⁸, matching the data.
     This is a **retrodiction** only.

## Pre-registration 2 (committed before computing any ρ beyond 10¹⁵)
**Inputs** (continued fraction of frac θ, computed to q ~ 10⁹⁵): the partial quotients ≥ 60 are
- 141 (q = 10^4.68 → 10^6.83);
- 80 (10^6.83 → 10^8.74);
- **645 (q = 10^49.51 → Q = 10^52.32)**;
- 94 (10^59.0 → 10^61.0);
- 100 (10^72.9 → 10^74.9).

**Model predictions** for plastic n = u_m with 10¹⁵ < n ≤ 10⁸⁰, projection {1,2}:
- **F1 (plateau):** for 10¹⁵ < n < 10⁶⁶, ρ₁₂/n ≤ 1/140 for every n, and lies in [1/145, 1/138] for at least
  85% of n.
- **F2 (next drop):** the model crosses 1/400 at n ≈ 8·10⁶⁷, so the first n beginning a run of three
  consecutive n with ρ₁₂/n < 1/400 lies in [10⁶⁷, 10⁶⁹].
- **F3 (new floor):** for 10⁷⁰ ≤ n ≤ 10⁸⁰, ρ₁₂/n ≤ 1/600 for every n, and lies in [1/660, 1/630] for at
  least 80% of n. The partial quotients 94 and 100 are smaller than 645, so they cannot change the floor.
- **F4 (dips are rare):** in both plateaus, at most 15% of n fall below half the plateau value.
