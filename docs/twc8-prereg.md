# TWC-8 preregistration: which Hecke character carries the sl and 1/sl order-12 zeros?

Written before the full run. Context: `docs/twc7-results.md`. There, cl zeros at order-12 positions d = j·m
(m = (p−1)/12) matched central zeros of L(1, ψχ_j) at 12/12 primes. For sl and 1/sl (which includes U at p = 109),
the 2-adic twist η could not be pinned down because conductors were not validated per character.

## What was looked at before writing this

Two smoke runs, both at most three primes, looking only at functional-equation checks and conductors (plus one
already-known cl zero):
- At p = 109, j = 1, each of the 8 characters η of the primary residues mod 8 has exactly one conductor 2^k·p
  (k = 0..12) with `lfuncheckfeq` ≈ −55. Every other k gives about −5. So validation is sharp.
- At p = 61 and 193, trivial η: the best k **depends on j** (61: k = 4 for j = 7, k = 5 for j = 2). The reason is
  that χ_j is nontrivial on the units for some j, so the 2-part of the conductor moves with j mod 4. This is the
  bug in TWC-7: `twc7_match.py` used one conductor per η for all j. Its sl/1/sl "matches" are withdrawn.

## Method (`poc/stepanov/twc8_hecke.py`)

- Primes: all p ≡ 1 mod 12 with p < 1300 (49 primes).
- Characters: for each η (8 of them) and j = 1..11, scan k = 0..11 at about 100p coefficients. Call (p, η, j)
  **validated** if the best `lfuncheckfeq` ≤ −30 and the second best ≥ −15. Unvalidated triples are counted and
  excluded.
- Zero: validated and |L(1)| < 1e−10.
- Series zero sets (exact, mod p) come from `twc7_order12.json`, restricted to positions eligible for that series.

## Predictions

| id | statement | pass if |
|---|---|---|
| H0 (control) | trivial η reproduces the cl zero set at every eligible j | 49/49 primes |
| H1 | some single η (fixed across p and j) reproduces the sl zero set at every eligible j | some η matches at 100% of primes |
| H2 | same for 1/sl (= U for p ≡ 5 mod 16) | as H1 |
| H3 | validation succeeds for ≥ 95% of (p, η, j) triples | ≥ 95% |

Scoring is on all 49 primes, with exact set equality on eligible j. "Empty = empty" agreements count, so I also report
the number of primes where the series zero set is nonempty, and the result on those alone. H1 and H2 count as
**informative** only if the matching η also hits on ≥ 3 nonempty primes. If H1 or H2 holds only with η depending on p
mod 16, that is reported as a fail as written, with a post-hoc note.

## Addendum: confirmation test (written after the first run, before the confirmation run)

The first run (`twc8.log`) showed two defects, both diagnosed after seeing the outcome:
1. **Missing Euler factor at 2.** At d = jm ≡ 3 (mod 4), χ_j(i) = i⁻¹, so α·χ_j(α) is unit-invariant: the character
   is unramified at (1+i). Its a_n at even n must be kept. All 84 unvalidated triples were of this kind. With the
   factor included (`twc8_fix.py`) all 84 validate at conductor 4p.
2. **Generator labelling.** With an arbitrary primitive root g, χ_j can be χ_{7j}. The misses were exactly the primes
   where g^{(p−1)/4} ≢ i mod λ (i ↦ r = −a/b). Canonical choice: g with g^{(p−1)/4} ≡ r.

**Confirmation prediction C1.** Fresh primes p ≡ 1 mod 12 with 1300 < p < 2300; none of them was looked at in TWC-8.
Use trivial η, canonically normalized g, and a_n summed over **all** α (weight ¼) when α·χ_j(α) is unit-invariant,
over primary α otherwise. Scan the conductor 2^k·p for each (p, j). Prediction: for every series F ∈ {cl, sl, 1/sl} and
every prime, {eligible j : p ∣ coef_F(jm)} = {eligible j : L(1, ψχ_j) = 0}, with every L-function validated. Pass:
100% agreement and ≥ 4 nonempty cases. Any miss fails C1 as written.
