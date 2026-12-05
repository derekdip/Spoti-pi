# LEG-2: a height-two Legendre formula for the lemniscate numbers? Predictions (before the code runs)

## Object and candidate

- **Object.** A_n = n!·[z^n] sl(z), for n ≡ 1 mod 4 (the only n with A_n ≠ 0), n ≤ 801, at the inert primes
  p = 3, 7, 11, 19, 23.
- **Candidate.** F(n) = Σ_{h odd} ⌊n/p^h⌋. This is Legendre's v_p(n!) = Σ_h ⌊n/p^h⌋ restricted to odd h, whose
  smooth part is n·p/(p² − 1).

**Disclosed peek.** Before this preregistration, the values at p = 3, n = 101, 201, 301, 401 were seen
(v = 37, 75, 112, 150). The residuals v − F there are 1, 1, 0, 2.

## Predictions

| id | statement | prediction |
|---|---|---|
| D1 | F(n) ≤ v_p(A_n) for every n and p tested (a lower bound) | lean pass |
| D2 | v_p(A_n) = F(n) exactly for every n | fail (the peek already shows residuals 1, 1, 2 at p = 3) |
| D3 | the residual r = v_p(A_n) − F(n) is at most the number of base-p digits of n | uncertain |
| D4 | post-hoc search, labelled as such: test whether r is an exact simple function from a small declared family. The family is v_p(n + j) and v_p(k + j) for \|j\| ≤ 4 with k = (n − 1)/4; v_p((n ± 1)/2); the number of carries when adding n's base-p digits to those of various small numbers; and the base-p² digit sum. If one fits every n at every p, it is a candidate exact formula, to be confirmed on n in (801, 1201] | exploratory |
