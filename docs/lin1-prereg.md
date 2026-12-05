# LIN-1: the linear-term match in the Alpöge-Claude argument, checked in the simplest cases. Predictions (before the code runs)

## The target (Rubinstein, Part II §6.6-6.7)

Both sides of the comparison grow like a log a. The argument says something about primes only if the coefficient of
a also agrees:

- **Divisibility side.** The expected value of the weighted prime sum
  P = Σ (1 − χ_D(p^h)) log p · (a/p^h − w)_+
  is M = a(log a − 1 − γ + L′/L(1, χ_D) − log w). This follows from the prime number theorem and Mertens' theorem in
  progressions.
- **Size side.** Squared Gaussian size and the count of forms give a(log a − 1 − log Ω − log w − log v + log π), with
  v = √|D|/2.
- **Why they agree.** The two match if and only if log Ω = γ + log(2π/√|D|) − L′/L(1, χ_D) (II.54). That is
  Kronecker's limit formula in its Chowla-Selberg form. The explainer says this match is the reason the method can
  work at all.

## Checks

| id | check | prediction |
|---|---|---|
| K1 | D = −4: with Ω = Γ(1/4)^4/(4π²) = 2π(ϖ/π)², log Ω = γ + log π − L′/L(1, χ_{−4}) to 40 digits | pass |
| K2 | D in {−3, −7, −8, −11, −19, −43, −67, −163} (class number 1) and {−23, −31, −47, −71} (class numbers 3, 3, 5, 7): with Ω the geometric mean over reduced forms of 4π y \|η(τ)\|^4, the same identity holds to 30 digits | pass. The normalisation 4π y \|η\|^4 is inferred from D = −4, so a failure would point to the normalisation, not the identity |
| R1 | real primes, D = −4, w = 1, a = x up to 10^7: (P − M)/√x stays in [−3, 3]. This is the size of error the argument has to prove, measured on actual primes | pass |
| A1 | lemniscate numbers A_n (n ≡ 1 mod 4, n ≤ 401): log A_n² / (n log n) ≥ 1.7 at n = 401, the size defect (D3) | pass |
| A2 | for the same A_n, the inert-prime divisibility D_n = Σ_{p inert} 2 v_p(A_n) log p, minus the full-model value n(log n − γ + L′/L(1, χ_{−4})), divided by n at n = 401: the linear shortfall from rounding (defect D1) | uncertain. Reported, not scored |
| T1 | the Gaussian theta of Z[i], normalised: r_k = T_{4k}/(T_0 (ϖ/π)^{4k}). Check that 4^k r_k is an integer for k ≤ 100 (within 10^-50) | pass |
| T2 | the same objects: size log(4^k r_k)² / (n log n) at n = 400 is between 0.8 and 1.2 (Gaussian size) | pass |
| T3 | the same objects: inert-prime divisibility D_n / (n log n) at n = 400 is ≤ 0.5 (divisibility falls short; Rubinstein §I.4.1 reports v_3 = 14 against 45 at n = 120) | pass |

## What the outcome would mean

- **K1, K2 and R1 pass:** the linear-term identity is exact and checkable to high precision. The distance to RH is
  then entirely the O(√x) behaviour of P − M, which no classical object reaches.
- **A1-A2 and T1-T3 behave as predicted:** in Q(i) each classical object has one of the two needed properties and
  not the other. The lemniscate numbers have full divisibility but twice the size; the theta derivatives have
  Gaussian size but deficient divisibility. The argument's quoted local theorem (hypothesis (B)) is the claim that
  its theta kernels have both at once. This would locate that theorem as the part with no classical model.
