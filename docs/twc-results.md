# TWC-1 results: twist per prime in the Q(i) model

Preregistration: `docs/twc-prereg.md` (commit 735c57a).

- **Code:** `poc/stepanov/twc1.py`
- **Output:** `twc1.log`, `twc1.json`
- **Post-hoc:** `twc1_posthoc.py`, `twc1_posthoc.log`

The run is exact: rational arithmetic and Q(√q) arithmetic.

## Disclosures

- **A bug in the first run.** The Newton power-sum recursion counted the c₀ term twice for j > deg. The built-in check
  caught it: at q = 3, n = 6, the exact twisted jet was 148984.08 against 55869.03 by numerical differentiation, a
  ratio of 8/3. I stopped the run, but it had already finished. Its output is kept as `twc1_buggy.log` and is invalid.
  After the fix, exact and numeric agree (55869.03085), and the check is now an assertion. The buggy run also showed
  all-pass verdicts, so its verdict line carries no information.
- **Pilot output in the log.** `twc1.log` begins with the pilot's output, because `twc_pilot` runs its top level on
  import.
- **Post-hoc analyses** are labelled as such below.

## Objects

- **U_n** = dⁿ(℘ − z⁻²)(0), the untwisted jets (Hurwitz family).
- **T_{q,n}** = Σ_c χ_q(c)℘⁽ⁿ⁾(cϖ/q) for q = 3, 7, 11, where χ_q(α) = (Nα/q).
- **Range:** n ≡ 2 (mod 4), 2 ≤ n ≤ 302.
- **Factorisation:** the q-division polynomial (of degree 4, 24 and 60) splits over Q(√q) into two factors of
  degrees 2+2, 12+12 and 30+30, one for each value of χ. Every T_{q,n} came out as B·√q with B rational, as
  expected.

## Verdicts

| id | result | value |
|---|---|---|
| S1 periodicity mod p − 1 | **pass** | 16/16 split primes with p − 1 ≤ 150, for every object |
| S2 share of split p ≤ 300 bad | **pass** | U 0.14, T3 0.14, T7 0.17, T11 0.31; prediction band [0.10, 0.45], heuristic 0.22 |
| S3 some twist clears every (p, n) bad for U | **pass** | 0 failures among the 26 bad (p, n) for U, p ≤ 1000 |
| S4 shared bad classes | **pass** | U and T3: 0; U and T7: 2; U and T11: 0; all four: 0 |
| S5 different sporadic primes | **pass** | p ≤ 300: U {61, 109, 197, 277}; T3 {37, 53, 89, 197}; T7 {53, 109, 149, 197, 241}; T11 {41, 53, 61, 89, 113, 173, 229, 241, 281} |
| I1 twists keep the inert rate ⌊np/(p²−1)⌋ | **pass** | min(v − g) = 0 for all 23 (twist, p) pairs |
| I2 the rate is attained for twists | **pass** | equality share 0.58–0.98. The lowest, 0.58, is for T11 at p = 7, which is exempt from I2 (p < 11) |
| I3 untwisted deficit at most 1 | **pass** | min −1 |
| C1 conductor valuations negative | **fail as guessed** (it was marked uncertain) | v_q(T_{q,n}) ≥ 0 for all n; see the post-hoc below |

## What it shows

1. **Sporadic divisibility is real, periodic and depends on the twist.** For every object, the split primes that divide
   some jet are a quarter-ish of all split primes. Divisibility is fixed by n mod (p − 1), the analogue of outline
   Prop. 6.4 (Hasse invariant / Kummer congruence). The bad primes differ from object to object, and no (p, n) is bad for
   all three twists and U. This is the one-variable form of the reason Theorem C picks a twist for each prime: no single
   object is free of extra divisibility, but at each prime some twist is.
2. **Twisting costs nothing on the side that matters.**
   - Every twist keeps the full inert rate ⌊np/(p²−1)⌋, with equality in most cases. It is attained in about 90% for
     p ≥ 19, which is outline Theorem 6.2's "the bound is attained" for twisted values.
   - The untwisted family is worse in two ways the twists are not.
     - It falls 1 short of the rate exactly when (p² − 1) | (n + 2): at p = 7 for n = 46, 94, 142, …, and at p = 11 for
       n = 118 and 238.
     - It has von Staudt-type denominators at split primes: 5, 13, 17, 29, … divide denominators of U_n.
   - The twisted jets, translates by q-torsion with no pole, are integral at all split primes and have no inert
     deficit.

## Post-hoc (not preregistered)

- **Bad residue classes n mod (p − 1)** (`twc1_posthoc.log`):

  | p | U | T3 | T7 | T11 |
  |---|---|---|---|---|
  | 53 | – | 42 | 34, 38 | 38 |
  | 61 | 34, 54 | – | – | 30 |
  | 109 | **62, 98** | – | **62, 98** | – |
  | 197 | 186 | 178 | 146 | – |
  | 241 | – | – | 62 | 214 |

  The prime 109 is bad for U and T7 in *exactly the same two classes*. Under independence that has probability about
  (1/109)², so it is not chance. Some congruence must link U and T7 modulo a prime above 109; note χ₇(109) = +1. I have
  not explained it. It does not affect the mechanism, because T3 and T11 both clear 109. But it means twists are not
  independent at every prime, which is why the proof chooses a twist from a *family* at each prime rather than using one
  fixed twist.
- **The conductor prime.** v_q(T_{q,n}) follows the inert rate ⌊nq/(q²−1)⌋ (q is itself inert in Q(i)), with
  deviations:

  | q | deviation range | share exactly on the rate |
  |---|---|---|
  | 3 | −3 … 0 | 0.83 |
  | 7 | −2 … +2 | 0.34 |
  | 11 | −1 … +1 | 0.39 |

  So at its own conductor a twist loses the clean guarantee: deficits up to 3, and the rate is no longer attained
  regularly. This fits the proof's requirement that ξ_ℓ have conductor prime to ℓ. It is weak evidence only. In the
  proof the requirement is about the index (denominators uniform across twists), which this model does not test.

## Limits

This is a one-variable model over Q(i), with quadratic twists of three conductors. In the proof the twists are m-fold
anticyclotomic characters of U(1) over E, and what must be controlled at each ℓ is a congruence number of lifts, not the
valuation of one value. The model reproduces the *shape* of the mechanism (sporadic, periodic, twist-dependent
divisibility, and a twist that is clean at each prime) but not its quantitative content. That content is the Selmer
budget f a log³b/(mk).
