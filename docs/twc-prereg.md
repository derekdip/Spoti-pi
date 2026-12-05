# TWC-1: does a twist at each prime remove sporadic divisibility? Predictions (before the main code runs)

## Why

In the shortened proof, Theorem C reads the lower bound at each prime ℓ through a twist ξ_ℓ chosen for ℓ, with
conductor prime to ℓ (`docs/rh-theorem-c.md` §5). The reason given: untwisted CM values carry sporadic extra
divisibility, like irregular primes, and no single object is good at every prime. This is a one-variable test of that
mechanism for Q(i).

## Objects (all exact)

- The lattice Λ = ϖZ[i], with ℘ = 1/sl², so that ℘'² = 4℘³ − 4℘ (g2 = 4, g3 = 0).
- Jets of order n ≡ 2 (mod 4), with 2 ≤ n ≤ 302 (weight k = n + 2 ≡ 0 mod 4).
- **U (untwisted).** U_n = dⁿ/dzⁿ (℘ − z⁻²)(0), equal to (n+1)!·G_{n+2}(Λ). These are rational numbers, the
  Hurwitz-number family.
- **T_q (twisted).** For an inert prime q ∈ {3, 7, 11}, put χ_q(α) = (Nα / q), a quadratic character of conductor q
  that is trivial on units and anticyclotomic. Then
  T_{q,n} = Σ_{c ∈ (Z[i]/q)^×} χ_q(c) ℘⁽ⁿ⁾(cϖ/q) = (n+1)!·qⁿ⁺²·ϖⁿ⁺²·Σ_α χ_q(α) α^{−(n+2)}.
  This is a twisted Hecke L-value up to Γ-factor and period.
- **Exact computation of T_{q,n}.**
  1. Write ℘⁽ⁿ⁾ = P_n(℘), with P_{n+2} = (4x³ − 4x)P_n″ + (6x² − 2)P_n′ and integer coefficients.
  2. Factor the q-division polynomial over Q(√q). Assign its factors to χ = ±1 numerically.
  3. Evaluate Σ P_n(roots) by Newton power sums.
  4. The result should be B·√q with B rational. This is checked, and B is the reported jet.
  - Fallback: if the factorisation for q = 11 is too slow (more than 30 min), T_11 is dropped. That is reported.

## Measurements

- **Split primes p ≡ 1 mod 4, 5 ≤ p ≤ 1000.** "p is bad for object X at n" means v_p(X_n) ≥ 1. Negative valuations
  (denominators, as in the von Staudt-type denominators of U) are listed separately, not counted as bad.
- **Inert primes p ∈ {7, 11, 19, 23, 31, 43, 47, 59} with p ≠ q.** Compare v_p(X_n) with g(n) = ⌊np/(p² − 1)⌋.
- **The conductor prime.** Report v_q(T_{q,n}).

The declared pilot (`poc/stepanov/twc_pilot.py`, `.log`) was untwisted only, for n ≤ 60 at p = 7 and 11. It showed
v_p(U_n) ≥ g(n) except at n = 46 and p = 7, where v = 5 against g = 6. That is a deficit of 1 at n + 2 = 48 = p² − 1,
plausibly a pole effect. It also checked the numerics of ℘ and ℘(ϖ/3)² = (3 + 2√3)/3.

## Predictions

| id | statement | prediction |
|---|---|---|
| S1 | periodicity: for each object and split p with p − 1 ≤ 150, whether p is bad at n depends only on n mod (p − 1), within the range (a Kummer/Hasse-type congruence), for ≥ 95% of (object, p) pairs | pass; less sure for T |
| S2 | per object, the share of split primes 5 ≤ p ≤ 300 that are bad at some n is in [0.10, 0.45] (heuristic: about (p−1)/4 classes, each bad with probability about 1/p, so about 1 − e^{−1/4} ≈ 0.22) | pass |
| S3 | twist per prime: for every (p, n) with p bad for U, at least one T_q is not bad at the same (p, n) | pass (chance failure about Σ p⁻³) |
| S4 | independence: bad residue classes (p, n mod (p−1)) shared by U and a given T_q, for p ≤ 300, number at most 3 for each q; classes bad for all available objects number 0 | pass |
| S5 | different objects have different sporadic primes: the sets of split p ≤ 300 bad for U and for each T_q are not equal | pass |
| I1 | inert rate for twists: v_p(T_{q,n}) ≥ g(n) for all n and all inert p ≠ q in the list | pass (uncertain: translates by q-torsion have no pole, so the full rate is expected) |
| I2 | the rate is attained for twists: among n with g(n) ≥ 1, equality v_p = g(n) holds for ≥ 70% at each inert p ≥ 11 | pass (uncertain) |
| I3 | untwisted: v_p(U_n) − g(n) ≥ −1 for all n and inert p in the list (pilot deficit of 1) | pass (uncertain) |
| C1 | conductor: v_q(T_{q,n}) < 0 for most n, so the twist is unusable at its own conductor prime | uncertain; reported as found |

**Interpretation.** If S1–S5 pass, the one-variable model shows the mechanism of outline §5: sporadic divisibility is
real, periodic and twist-dependent, and some twist avoids it at each prime. If I1 and I2 pass, twisting preserves the
guaranteed inert divisibility, so the twist costs nothing on the side that matters.
