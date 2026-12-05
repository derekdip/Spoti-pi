# TWC-2: why the sporadic primes are where they are. Predictions (before the confirmatory code runs)

TWC-1 showed that sporadic split-prime divisibility of the jets is periodic and depends on the twist. This test asks
for the *reason*.

## What the exploration found (post-hoc, disclosed)

The exploration files are `poc/stepanov/twc2_explore*.py`, `twc2_units.gp`, and the session transcript.

1. **Periodicity is the Hasse invariant.**
   - For every split p tested (5 … 109) and every object (U, T3, T7, T11), J_{n+p−1} ≡ H_p·J_n (mod p) exactly.
   - Here H_p is the Hasse invariant of y² = x³ − x, the coefficient of x^{p−1} in (x³ − x)^{(p−1)/2}.
   - This is the identity (d/dz)^p = H·(d/dz) for the invariant derivation mod p.
   - At inert p, H = 0, which is where forced divisibility begins.
2. **Class groups do not explain it.** At p = 61, every subfield of the ray class fields mod 𝔭 and mod (1+i)³𝔭 of
   relative degree ≤ 15 has class number 1. That covers every character that could be relevant to U's bad classes,
   k = 36 and 56, and their reflections 1 − k. So the stray divisibility is not a class-group phenomenon, unlike
   irregular primes for Bernoulli numbers.
3. **Units do explain it, in the one case looked at.**
   - **Background.** By the Coates–Wiles explicit reciprocity law, the jets are logarithmic derivatives of elliptic
     units. With class number 1 the elliptic units should be, up to an index prime to p, all the units.
   - **Expected criterion.** "p divides the jet in class k" should mean "the ω^k-eigencomponent of the global units is
     a local p-th power at the prime above 𝔭".
   - **What was observed at p = 61.** Let F_5 be the relative-degree-5 subfield of the ray class field mod 𝔭, whose
     characters have order 5. Its 4 fundamental units have image of rank 3 in U¹/(U¹)^p at the totally ramified
     prime, so one eigencomponent is degenerate. U has exactly one bad class with ω^k of order 5, namely k = 36.
   - **Controls in the exploration, all full rank.**
     - p = 61 at d = 3: no bad class of order 3.
     - p = 13 at d = 3.
     - p = 29 at d = 7.

## The hypothesis (H)

**Setting.**
- Let X be U or T_q, p a split prime, and d a divisor of (p − 1)/4.
- F_d is the subfield of relative degree d over K = Q(i) of the ray class field mod 𝔭.
- For T_q, set L = F_d(√−q), the field cut out by the twist χ_q.
- The local map sends global units to ⊕_{𝔔 | 𝔭} U¹(𝔔)/U¹(𝔔)^p via the p-adic log, where the 𝔔 are the primes
  ramified of index d.

**Definitions.**
- **For U:** def = (d − 1) − rank(image of the units of F_d).
- **For T_q:** def = d − (rank(image of the units of L) − rank(image of the units of F_d)). This is the deficiency in the
  χ_q-part.

**Prediction:**
- def_U(p, d) = #{bad classes k of U, k mod (p − 1): k ≢ 0, ord(ω^k) | d};
- def_{T_q}(p, d) = #{bad classes k of T_q: ord(ω^k) | d}.

Bad classes are those of TWC-1 (`twc1.json`), which are complete for p ≤ 300.

## Confirmatory cases (none used in the exploration)

**Set A (predicted def > 0).**

| object | p | d | predicted def | from bad classes (k, order) |
|---|---|---|---|---|
| U | 61 | 15 | 2 | (36, 5), (56, 15) |
| U | 277 | 23 | 1 | (252, 23) |
| U | 109 | 27 | 2 | (64, 27), (100, 27) |
| T3 | 37 | 9 | 1 | (28, 9) |
| T3 | 53 | 13 | 1 | (44, 13) |
| T7 | 53 | 13 | 2 | (36, 13), (40, 13) |
| T11 | 41 | 5 | 1 | (32, 5) |
| T11 | 113 | 2 | 1 | (56, 2) |
| T11 | 241 | 10 | 1 | (216, 10) |
| T11 | 53 | 13 | 1 | (40, 13) |

**Set B (predicted def = 0).** Every (X, p, d) with split p ≤ 113, d | (p − 1)/4, 2 ≤ d ≤ 7, X ∈ {U, T3, T7, T11}, with
no bad class of order dividing d, apart from (U, 61, 5), (U, 61, 3), (U, 13, 3) and (U, 29, 7), which were used in the
exploration.

**Limits.** A time limit of 20 min per case. Cases that time out are reported as not run. The base prime is 𝔭 =
`idealprimedec(K, p)[1]`. Fields come from PARI's `bnrclassfield`, and units from `bnfinit(·, 1)`, which assumes GRH
for the class group and unit computation (noted, with the obvious irony). Class numbers are reported too.

## Predictions

| id | statement | prediction |
|---|---|---|
| A | every Set-A case that finishes has def equal to the predicted value | pass |
| B | every Set-B case that finishes has def = 0 | pass |
| N | no field in A or B has class number divisible by p | pass |

**Interpretation.** If A and B pass, the stray primes are explained: a jet vanishes mod p exactly when a global unit, in
the matching Galois eigencomponent, is locally a p-th power at 𝔭. This is a p-adic regulator condition, the CM
analogue of a Wieferich-type condition. Twisting changes the field (F_d versus F_d(√−q)) and so changes which units
are tested. This is why the stray primes move with the twist. It is also the finite-level shadow of what the proof's
`New/Congruences` bounds with Euler systems, namely Selmer groups, which are dual to these local-versus-global unit
quotients.
