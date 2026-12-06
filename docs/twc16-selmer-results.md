# TWC-16b results — the {6} selection rule is a 2-descent law

Pre-registration: `docs/twc16-selmer-prereg.md` (6b2326c). Code: `poc/stepanov/twc16_selmer.py`.
Data: `twc16_selmer_13_20000.json`.

## Validity
554 of 555 primes are valid, with local image sizes 16 at (1+i) and 4 at λ. p = 7549 is excluded: sampling found
only 15 of the 16 local classes at (1+i).

## Pre-registered outcomes
- **S1 — PASS.** All 23 cl{6} zeros have s = dim Sel₂ − 2 = 2.
- **S2 — FAIL as written.**
  - {s ≥ 2} is {p ≡ 1 mod 8 and (1+i) a square mod λ}: 129 primes. That is twice the zero-selection class.
  - Zeros occur only in its p ≡ 1 mod 16 half: 23 of 63 primes.
  - The p ≡ 9 mod 16 half has **0 zeros in 66 primes**, where about 20 would be expected at the in-class rate.
- **S3:** 106 of the 129 primes with s = 2 have L ≠ 0, including 40 of the 63 in the p ≡ 1 mod 16 half.

## Post-hoc: an exact 2-adic valuation law (554/554 primes, no exceptions)
Y = |S₆|²/p^{1/2}, with Y_min = 8:

| s | p mod 16 | Y/8 | Count |
|---|---|---|---|
| 0 | 5, 13 | odd² | 287 |
| 0 | 1, 9 | 2·odd² | 138 |
| 2 | 9 | **2³·odd²** (never 0) | 66 |
| 2 | 1 | 0 (23); 2⁵·odd² (30); 2⁷·odd² (10) | 63 |

**Reading through the 2-part of BSD.** The excess power of 2 over the base for each p mod 16 behaves exactly like
|Ш(E^λ/K)[2^∞]|:
- **p ≡ 9 mod 16:** the Selmer excess is always Ш[2] ≅ (Z/2)² (2³ / 2¹ = 4). So the rank is 0 and L ≠ 0. That is
  the missing half of the selection rule: a **second-descent (Cassels–Tate) obstruction**, not a first-descent one.
- **p ≡ 1 mod 16:** the excess is either rank ≥ 2 (all 23 zeros, consistent with TWC-14's points) or a larger
  Ш[2^∞] of order 16 or 64.
- **s = 0:** the odd part is a perfect square (TWC-14 P2), and the 2-part is fixed by p mod 16. That is
  consistent with Tamagawa and torsion factors at 2.

## Status
- **Theorem-shaped claim, not proved:** for p ≡ 9 mod 16 with (1+i) a square mod λ, the Cassels–Tate pairing on
  Sel₂(E^λ/K)/E[2] is non-degenerate. This would give rank 0 and L(1, ψχ₆) ≠ 0.
  - It could be proved by a second (4-)descent.
  - The 2-adic valuation of the Gauss sum (Asai/Ônishi-style congruences) would give an independent proof.
- **Not yet checked:** the analogous laws for {9}, {3} (quartic twists) and for the pair classes.
