# Plastic lattice — results of pre-registration 2 and the final picture

Pre-registration: `docs/plastic-results-and-prereg2.md` (40a3be9). Code: `poc/app/plastic_eval2.py`,
`plastic_tail.py`; log: `plastic_eval2.log`. The test covered plastic n = u_m with 10¹⁵ < n ≤ 10⁸⁰:
500 values, none examined beforehand.

## Outcomes
- **F1 (plateau) — FAIL as written.**
  - The maximum is ρ₁₂/n = 1/141.5, which is correct: nothing beats the floor.
  - Only 77.8% of n lie in [1/145, 1/138], against 85% required. 74 of 418 are deeper dips.
- **F2 (next drop) — FAIL as written.** The first run of three values below 1/400 starts at n = 10⁴⁸·¹, not
  in [10⁶⁷, 10⁶⁹]. It is a cluster of dips, not the onset of the drop.
  - The structural drop itself happens where the model put it: values cross 1/400 repeatedly around
    10⁶⁷–10⁶⁸, and the new floor is established by 10⁶⁹.
- **F3 (new floor) — PASS.** For 10⁷⁰ ≤ n ≤ 10⁸⁰ the maximum is ρ/n = 1/646.4, and 84% of n lie in
  [1/660, 1/630]. The predicted value was 1/645.6.
- **F4 (dips rare) — PASS.** Dip fractions are 13.2% and 9.8%, against at most 15%.

## What the failures showed (post hoc)
The dips come from **the lattice's own arithmetic, not from θ**.
- They are attained at denominators q ≈ n^{0.75–0.95}, often with h₀ = 0, which means
  gcd(u_m, u_{m+1}) > 1. Such common factors occur for 37% of m.
- The finite continued fraction of u_{m+1}/u_m agrees with CF(θ) up to log q / log n = 0.732 on average.
  The model predicts 3/4, because |u_{m+1}/u_m − θ| ~ n^{−3/2}.
- Beyond that point the partial quotients follow **Gauss–Kuzmin** statistics:

| Partial quotient | Observed | Gauss–Kuzmin |
|---|---|---|
| 1 | 0.405 | 0.415 |
| 2 | 0.184 | 0.170 |
| 3 | 0.093 | 0.093 |
| ≥ 100 | 0.0128 | 0.0144 |

## Final picture: why the plastic lattice looked near-optimal
For a d = 3 recurrence lattice n = u_m, z = (1, u_{m+1}, u_{m+2}), the 2-D figure of merit is

  ρ₁₂/n ≈ min( 1/a*(n), 1/A_tail(m) ), where
- **a\*(n)** is the largest partial quotient a_{k+1} of CF(θ) whose convergent has "switched on". That
  happens once n^{3/2} ≳ 1.75·q_k·q_{k+1}, because the recurrence error e_m ~ θ^{−m/2} masks it before.
  This is the **structural** part. It is confirmed in two regimes: the floor 1/141.5 from about 3·10⁸, and
  1/646 from about 10⁶⁹.
- **A_tail(m)** is the largest partial quotient in the last quarter of the continued fraction of
  u_{m+1}/u_m, including collapses from common factors. This part is **random**, Gauss–Kuzmin-like, and
  produces sporadic dips.

**Comparison of the recurrences:**
- **Fibonacci** is optimal because both terms vanish: u_{m+1}/u_m has continued fraction exactly
  [1, 1, …, 1], the continued fraction of φ, with no random tail, and consecutive terms are coprime.
- **Plastic** looked near-optimal up to n ≈ 2·10⁴ because its partial quotients are ≤ 12 up to q = 48 131,
  and the switch-on delay postpones the 141 until n ≈ 10⁸. In the tested range only small-n tail effects
  existed.
- **Tribonacci** has 305 (after q = 47) and 152 for θ² (after q = 18), which switch on almost immediately.
- **The totally real cubic** is not Pisot, so there is no agreement zone with θ at all.

**Consequence.** No cubic recurrence lattice can stay within a bounded factor of optimal for all n.
- That would require CF(θ) to have bounded partial quotients. No cubic irrational is known to have them,
  and it is widely believed none does (an open problem).
- Even then, the random tail alone degrades ρ/n like 1/(the largest of about (1/4)·log n Gauss–Kuzmin
  draws).
- Plastic's good behaviour was a **finite-range coincidence**, not structure.

**Tally.** Pre-registration 1: 0/4 (timing model missing the recurrence error). Pre-registration 2: 2/4. The
two misses were caused by the tail mechanism, identified only post hoc.
