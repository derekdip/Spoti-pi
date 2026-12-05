# LEG-2 results: a height-two Legendre formula for the lemniscate numbers

Predictions: `docs/leg2-prereg.md`, with the disclosed peek. Code: `poc/stepanov/leg2.py` and `leg2_search.py`
(each under 1 s). Logs: `leg2.log`, `leg2_search.log`.

## Setup and counts

201 values of n (n ≡ 1 mod 4, n ≤ 801) at each of p = 3, 7, 11, 19, 23: 1005 cases in all.

| p | r = v_p(A_n) − Σ_{h odd} ⌊n/p^h⌋: counts |
|---|---|
| 3 | r=0: 52, r=1: 98, r=2: 35, r=3: 12, r=4: 3, r=5: 1 |
| 7 | r=0: 123, r=1: 73, r=2: 4, r=3: 1 |
| 11 | r=0: 141, r=1: 54, r=2: 6 |
| 19 | r=0: 186, r=1: 15 |
| 23 | r=0: 186, r=1: 13, r=2: 2 |

## Verdicts

| id | outcome |
|---|---|
| D1 | **pass.** Σ_{h odd} ⌊n/p^h⌋ ≤ v_p(A_n) in all 1005 cases |
| D2 | **fail, as predicted.** The formula is exact in 688 of 1005 cases. That is 26% of cases at p = 3, rising to 93% at p = 19 and p = 23 |
| D3 | **pass.** The excess never exceeds the number of base-p digits of n (the largest is 5, at p = 3) |
| D4 | **no exact formula found.** None of the 43 declared candidate functions matches r everywhere. The best, v_p(n + 1), matches 740 of 1005, against 688 for the constant 0. So it explains almost nothing |

## Extra (post-hoc, not in the prereg)

- **The excess is not periodic.** It is not periodic in n modulo (p² − 1)·p^e for e = 0, 1, 2. At p = 3, every
  residue class takes more than one value.
- **So it is not a simple Kummer-type congruence.**

## What this says

- **A sharp lower bound holds in every case tested.** v_p(A_n) ≥ Σ_{h odd} ⌊n/p^h⌋. This is Legendre's formula
  with only the odd powers of p kept: the factorial n! has v_p(n!) = Σ_h ⌊n/p^h⌋, and the lemniscate numbers keep
  exactly the odd-h part. It is the exact-integer form of the height-two rate n·p/(p² − 1).
- **The likely explanation.** It should follow from the formal group of y² = x³ − x, which has height two at
  inert p, by Lubin-Tate-style arguments. It is very likely known in some form. We have not found a reference, so
  it is recorded as verified for n ≤ 801 at five primes, not as proved.
- **The excess behaves like the numerators of Bernoulli numbers.** On top of the bound there is a small excess,
  at most the number of digits. It is frequent at p = 3 and rare and scattered at large p (p = 19: 15 of 201;
  p = 23: 15 of 201). This is the pattern of numerator divisibility: compare Kummer's irregular primes, where 37
  divides the numerator of B_32 for no structural reason. So the honest answer is:
  - "Legendre with odd powers only" is the identity, as a lower bound.
  - The exact value carries an extra arithmetic term that no simple digit or congruence rule captures.

## Correction (added after LEG-3; found on re-reading Rubinstein §III.12)

**The explainer already proves a stronger bound.** Theorem Le18 proves v_p(A_n) ≥ ⌊n p/(p² − 1)⌋ for every inert p
and every n. This is never smaller than our Σ_{h odd} ⌊n/p^h⌋, and is strictly larger in 149 of 201 cases at p = 3.
So the D1 bound is a weaker special case of a result we had not read.

**Most of the "irregular excess" was the slack in our weaker bound.** Measured against ⌊np/(p² − 1)⌋, the excess is 0
in 168, 196, 187, 193 and 188 of 201 cases at p = 3, 7, 11, 19, 23. The explainer also reports (§I.4.1) that the
excess over np/(p² − 1) is not bounded (4.625 at n = 1945 for p = 3). It lists as open whether equality holds in
(III.413) for every n. The "Bernoulli-numerator-like" reading in the section above should be read with this in
mind.
