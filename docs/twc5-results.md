# TWC-5 results: the 109 coincidence

The predictions are in `docs/twc5-prereg.md` (commit 1870152): exploration labelled post hoc, then R1–R4. The code is
`twc5_ubad_np.py`, which matches `twc5_ubad.py` exactly on p < 4000, and `twc5_replicate.py`.

## Preregistered replication, 4000 < p < 6000

| id | result |
|---|---|
| R1: upper mirror pairs ≥ max(4, 5 × null) | **FAIL as written**: 3 pairs (4909, 5821, 5869) against a null of 0.004 |
| R2: lower mirror pairs ≤ 1 | PASS (0) |
| R3: upper-half excess at p ≡ 5 mod 8, other halves near chance | **FAIL as written**: upper 10 vs 7.1 (1.41×, not ≥ 1.5×); p ≡ 1 mod 8 lower 2 vs 7.1 (outside 0.6–1.5) |
| R4: ≥ 1/3 of upper bad classes in pairs | PASS (6/10) |

**Why they failed.** The fresh range has only about 7 expected bad classes per cell, so the prereg was
underpowered. I set the thresholds without computing that. The signal itself replicated: 3 mirror pairs against
an expected 0.004.

**Extension, post hoc** (not preregistered; added because of the power problem): 6000 < p < 16000.

| quantity | observed | expected |
|---|---|---|
| p ≡ 5 mod 8, upper half: mirror pairs | **22** | 0.03 |
| p ≡ 5 mod 8, upper half: bad classes | 75 | 33.7 |
| p ≡ 5 mod 8, lower half: bad classes | 31 | 33.8 |
| p ≡ 5 mod 8, lower half: mirror pairs | 1 | |
| p ≡ 1 mod 8: bad classes | 35 and 32 | 33.3 and 33.4 |

So the mirror structure is real.

**The shape of the effect.** For p ≡ 5 (mod 8), the upper half (k > (p + 3)/2) has about 1/p singles **plus** about
1/p *pair events* per mirror orbit {k, (3p + 1)/2 − k}. The bad count is 75 ≈ 31 singles + 22 × 2. That is what one
expects if the upper-half coefficient is a product of a mirror-symmetric factor and a generic factor. Elsewhere,
everything is at chance.

## What this does to the 109 coincidence

| piece | status |
|---|---|
| U's two classes 64 and 100 at 109 | **one structural event**: a mirror pair, 64 + 100 ≡ (p + 3)/2 mod 108, the second smallest of 38 such U pairs below 16000 (13 + 3 + 22) |
| T7 vanishing at the same pair | twists also pair under the same mirror, but more rarely: for p < 2000, T3 1, T7 2, T11 1, against nulls of 0.04, 0.29 and 0.005. T7's two pairs are 109 and 1453 |
| U and T7 sharing that event | U–T7 is the only U–twist sharing for p < 2000. Its probability given the mirror structure is about Σ over U-pairs of 1/p ≈ 0.04 |

**Conclusion.** The "two coincident classes" were one event, not two. What is left is a single coincidence at
about 1-in-25 odds, which is unremarkable among the 6 object pairs compared. One more weak cross-twist hit appeared
at p = 53, where T3(44) mirrors T7(36) and T7/T11 sit at the self-mirror class 40. But p = 53 has only 6 upper
classes, so that is near chance.

## What is not explained

- **Why the mirror exists.** Two checks so far, both negative:
  - The values at mirror partners are *not* proportional by any factorial, power-of-2 or Hasse normalization tried
    (a search over 3125 exponent combinations).
  - The inverse elliptic logarithm s(z) mod p shows no zeros at all.

  The candidate mechanism in the prereg (the binomial symmetry of (1 − u)^{(p−1)/2}) is untested beyond that.
- **Why only the upper half, and why twists show it more weakly.** The upper half is n > (p − 1)/2. There the
  Laurent coefficients of ℘ come from convolving lower-half coefficients, which is a natural place for a product
  structure. The twists have no pole, which may weaken it. **This is speculation.**

In the reciprocity language of TWC-3, the mirror says that for p ≡ 5 (mod 8) the ω^k- and ω^{(p+3)/2−k}-components of
the elliptic unit often become local p-th powers together. The two characters differ by ω^{(p−1)/2}·ω^{2−2k}. That is
the shape of a reflection (Spiegelung) relation, but I have not derived one.
