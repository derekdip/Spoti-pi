# TWC-2 results: why the sporadic primes are where they are

Preregistration: `docs/twc2-prereg.md` (commit a80750c), which discloses the exploration.

- **Code:** `poc/stepanov/twc2.py`, `twc2_case.py`, `twc2.gp`
- **Output:** `twc2.log`, `twc2.json`
- **Exploration:** `twc2_explore*.py`, `twc2_explore.log` (it ends in a KeyError when it reaches the first inert prime,
  p = 7; the split-prime lines before it are complete), `twc2_explore3.log`, `twc2_units.gp`

## Verdicts

| id | result | detail |
|---|---|---|
| A (predicted deficiency matches) | **pass** | 7 of 10 cases ran, all exact; T7 (53, 13), T11 (241, 10) and T11 (53, 13) timed out at 20 min and count as not run |
| B (no deficiency where no bad class) | **pass** | 81 of 81 ran, all def = 0 |
| N (p does not divide any class number) | **pass** | every field in A and B has class number 1 |

Set A in detail:

| object | p | d | units (F; L) | rank (F; L) | def | predicted |
|---|---|---|---|---|---|---|
| U | 61 | 15 | 14 | 12 | 2 | 2 |
| U | 277 | 23 | 22 | 21 | 1 | 1 |
| U | 109 | 27 | 26 | 24 | 2 | 2 |
| T3 | 37 | 9 | 8; 17 | 8; 16 | 1 | 1 |
| T3 | 53 | 13 | 12; 25 | 12; 24 | 1 | 1 |
| T11 | 41 | 5 | 4; 9 | 4; 8 | 1 | 1 |
| T11 | 113 | 2 | 1; 3 | 1; 2 | 1 | 1 |

Notes:

- **The twisted cases are clean on the untwisted side.** In every twisted case, the base field F_d has full rank, so
  the untwisted units are fine there. The one degenerate direction appears only in the χ_q-part of the units of
  F_d(√−q). This is the twist dependence of TWC-1, seen at the level of units.
- **A disclosed peek.** During the smoke test I ran T11 (113, 2) and saw def = 1 before the driver ran. The driver
  reran it with the same result.

## The reason, in three layers

1. **Why divisibility repeats with period p − 1: the Hasse invariant.**
   - Modulo p, the invariant derivation D = d/dz of the curve y² = x³ − x satisfies D^p = H_p·D. Here H_p is the
     Hasse invariant, the coefficient of x^{p−1} in (x³ − x)^{(p−1)/2}.
   - So every jet satisfies J_{n+p−1} ≡ H_p·J_n (mod p). This was verified exactly for all four objects and all split
     p ≤ 109 in the exploration.
   - **At split p** (ordinary reduction), H_p is a unit. Divisibility therefore depends only on n mod (p − 1), which is
     TWC-1's S1.
   - **At inert p** (supersingular reduction), H_p = 0. This is where the forced inert divisibility starts. Its full
     rate p/(p² − 1) comes from the height-two formal group, as in the proof's normal form.
2. **What decides a bad class: a unit that is locally a p-th power.**
   - At a split p, the jets are, through the Coates–Wiles explicit reciprocity law, the logarithmic derivatives of
     elliptic units of the ray class fields of Q(i) of conductor 𝔭.
   - In every field tested the class number is 1. So the elliptic units are, up to index prime to p, all the units.
   - The jet in class k vanishes mod p **exactly when** the ω^k-eigencomponent of the global units is a local p-th
     power at the prime above 𝔭.
   - This matched in 7 of 7 positive cases and 81 of 81 negative cases, including a double deficiency matched by two
     bad classes (U at 61 and at 109).
   - So it is a *p-adic regulator* condition. It is not a class-group condition (class numbers are all 1), and so it
     is not the Bernoulli/irregular-prime mechanism. The closest classical analogue is a Wieferich-type condition: a
     specific global unit happens to be a p-th power locally.
   - Such coincidences have probability about 1/p per eigencomponent, which is why the bad primes look random and
     number about Σ (p−1)/(4p²) per object.
3. **Why a twist moves the bad primes.**
   - The twisted jet in class k tests the ω^k·χ_q-component of the units of a *different field*, F_d(√−q).
   - Whether that component is locally a p-th power is a separate accident from whether the untwisted component is.
   - Hence different sporadic primes for each twist, and at every prime some twist that is clean.

## Connection to the proof

**Selmer groups.** In the shortened proof, `New/Congruences` bounds the denominators of twisted lifts by the lengths of
Selmer groups. These are Galois-cohomology groups whose finite-level pieces are exactly quotients of local units by
global units, together with class groups. "A global unit is locally a p-th power in an eigencomponent" is a nonzero
element of such a group.

**Euler systems.** The proof controls them uniformly with Euler systems, for which elliptic units are the classical
example (Rubin), together with Taylor–Wiles primes.

**Why a twist at each prime.** For one fixed twist these accidents occur at unpredictable primes. For a family of twists
they occur in different places, so at each ℓ some twist avoids them. TWC-1 and TWC-2 are the one-variable, rank-one
picture of that step.

## Limits and loose ends

- **GRH-conditional computations.** Fields, units and class numbers are from PARI under its default GRH assumption.
  No `bnfcertify` was run.
- **The 109 coincidence is still unexplained.** U and T7 are bad at 109 in the same two classes. By layer 2 that is a
  coincidence of local p-th-power units in two different fields, F_27 and F_27(√−7), at both characters of order 27.
  The test of T7 at (109, 27) would need a field of degree 108 and was not attempted. Why the two unit modules
  degenerate together is not explained.
- **Only one mechanism tested.** Only the ray class fields of conductor 𝔭 and their quadratic twists were tested. The
  theory (Rubin's main conjecture for imaginary quadratic fields) predicts the same criterion in general.
