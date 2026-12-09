# Pre-registration — why the plastic recurrence lattice looked near-optimal, and when it will stop

Committed before running. The context is `docs/app-stage0-lattice-report.md`. In d = 3, the lattice
n = u_m, z = (1, u_{m+1}, u_{m+2}) mod n, built from the plastic recurrence u_{k+3} = u_{k+1} + u_k, stayed
within 1.2–1.5× of the best Korobov vector for n ≤ 18 000. Tribonacci and a totally real cubic drifted to 4×
and 2.6×.

## Exploratory findings so far (post hoc; `poc/app/plastic_explore.py`)
- **What breaks the other recurrences.**
  - Tribonacci and the totally real cubic fail because some 2-D projection error stops decaying.
  - For tribonacci the cause is early large partial quotients: 305 in CF(frac θ) after q = 47, and 152 in
    CF(frac θ²) after q = 18.
  - The totally real cubic is not Pisot (its second root has |·| = 1.247), so u_{m+1}/u_m does not converge
    fast enough to give a stable lattice.
- **Why plastic looked good.** Its 2-D projections match the best search; the deficit (about 2× in e²) is in
  the 3-D term. Its partial quotients are ≤ 12 up to q = 15 629; then a_{k+1} = 141, with
  q_{k+1} = 2 210 712.
  - For frac θ² the same 141 sits after q = 48 131, with q_{k+1} = 6 808 099. This follows from
    θ² = 1 + 1/θ.
- **Hypothesis.** Plastic is not special. It is a Pisot unit with complex conjugates, so the recurrence
  lattice approximates the Kronecker lattice of (θ, θ²) at the optimal rate. Its 2-D quality is governed by
  the ordinary continued fractions of θ and θ², which happen to be small below about 1.5·10⁴.

## Mechanism
In the 2-D projection (1, a) with a = u_{m+1} mod n, a/n ≈ frac θ. Its figure of merit ρ is
min q·max(1, |h₀|) over the dual lattice.
- The convergent (p_k, q_k) of θ gives ρ ≈ q_k·max(1, n‖q_kθ‖), so ρ/n ≈ max(q_k/n, q_k/q_{k+1}).
- A large a_{k+1} therefore drags ρ/n down toward 1/a_{k+1} once n ≫ q_k, and **permanently** once
  n ≥ q_{k+1}.

`poc/app/plastic_rho.py` computes ρ exactly from the convergents of a/n. It matched brute force in 3000 of
3000 random cases.

## Predictions (plastic n = u_m with 25 000 < n < 10¹⁵; none of these values has been looked at)
- **P1 (mechanism):** the exact ρ₁₂ (projection {1,2}, a = u_{m+1} mod n) agrees within a factor of 2 with
  the prediction min_k q_k·max(1, round(n‖q_k θ‖)) over convergents of frac θ with q_k ≤ n. The same holds
  for ρ₁₃ (a = u_{m+2} mod n) against frac θ². Agreement is required for at least 95% of the n values.
- **P2 (onset):** the first n with ρ₁₂/n < 1/30 lies in [2·10⁵, 1·10⁶]. The first n with ρ₁₃/n < 1/30 lies
  in [6·10⁵, 3·10⁶].
- **P3 (permanent floor):** ρ₁₂/n ≤ 1/120 for every n ≥ 2.3·10⁶, and ρ₁₃/n ≤ 1/120 for every n ≥ 7·10⁶,
  up to 10¹⁵.
- **P4 (the error follows):** n²·e²₁₂, the {1,2} ANOVA term of the worst-case error (exact, O(n)),
  increases by a factor of at least 50 from the smallest plastic n above 25 000 to the first plastic n
  above 2.3·10⁶. For a lattice whose partial quotients stayed bounded, only a logarithmic factor is
  expected.

**Consequence if these pass.** The good behaviour of the plastic lattice is a finite-range coincidence of
small partial quotients, not structure. By the same mechanism, no cubic recurrence can stay within a
bounded factor of optimal for all n unless the continued fractions of θ and θ² have bounded partial
quotients. That is believed false for every cubic irrational (a famous open problem).
