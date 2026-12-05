# HTH-2 results: rank-2 Hermitian thetas over Z[i] fail the β-free slice test

Predictions: `docs/hth2-prereg.md`, committed before the run. Code: `poc/stepanov/hth2.py` (120 digits; about 1 min).
Log: `hth2.log`. Data: `hth2.json`.

**Disclosure.** The first launch had the normalisation inverted: it multiplied by (s/2)^k instead of dividing. The
L1 control showed this immediately (c4 = 0.000153 instead of 1/6). The run was stopped, the line fixed, and the
script rerun. The results below are from the corrected run.

## Test

For each lattice and each coordinate functional, the one-variable site-0 slice of the normalised theta must be
3-integral in height-two coordinates if the kernel has the (B) form. This must hold for every functional; one
failure rules the lattice out. Degrees 4 and 8 do not depend on the sign of L± or on the unit e.

## Results (normalised coefficients, exactly identified)

| lattice | det | c4 (by functional) | c8 | verdict |
|---|---|---|---|---|
| L1 = Z[i]², split | 1 | 1/6, 1/6, 1/3, 1/3 | 17/2520, …, 13/315 | **fails at degree 4**, as predicted (P1): the HTH-1 obstruction |
| L2 = {x ≡ y mod (1+i)} (D4) | 2 | **0 in every functional** | 1/252 in every functional | **passes degree 4, fails at degree 8** (252 = 2²·3²·7) |
| L3 = {x ≡ y mod 2} | 4 | (3√2 − 4)/12 = √2/4 − 1/3 for l1; other functionals similar | — | **fails at degree 4** in 3 of 4 functionals. The functional l1 + i l2 passes degrees 4, 8 and 12 (sign +), which is not enough |
| L4 = {x ≡ iy mod (2+i)} | 5 | elements of Q(√5, i) with 3 in the denominator (e.g. min. poly 70312500x² − 9487500x + 77981) | unidentified | **fails at degree 4** in all 4 functionals |
| L5 = {x ≡ 2y mod (2+i)} | 5 | the same values as L4, permuted (L5 ≅ L4 via y ↦ −y) | unidentified | **fails at degree 4** in 3 of 4 functionals |

## Verdicts

| id | outcome |
|---|---|
| P1 | **pass.** L1: c4 = 1/6 exactly |
| P2 | **pass.** Every non-split lattice fails, at degree 4 (L3, L4, L5) or degree 8 (L2) |
| P3 | no candidate: no lattice passes in all functionals |

## Observations

- **D4 postpones the obstruction by one step but does not remove it.**
  - Its degree-4 slice coefficient vanishes identically, in every direction. This is consistent with the
    shells of D4 being spherical 5-designs, so that every degree-4 harmonic (here, holomorphic) polynomial sums
    to 0.
  - The first nonzero coefficient, c8 = 1/252, has 3² in the denominator.
  - In height-two coordinates the first correction term of L, T⁹/3, only reaches the slice at degree 12. So
    nothing can cancel a denominator at degree 8.
- **The 3 is everywhere.** 1/6 (rank 1), 1/252 (D4), √2/4 − 1/3 (L3), and 3 in the denominators of the Q(√5)
  coefficients (L4, L5). A bare lattice theta over Z[i], in the natural period normalisation, has these
  denominators at low degree.
- **A pattern worth testing (post-hoc idea, not tested).** Lattices of higher design strength push the first
  nonzero slice coefficient up: E8 as a Z[i]-lattice of rank 4 is a 7-design, and the Leech lattice (rank 12) an
  11-design. Once the first nonzero degree reaches 12, the term T⁹/3 of L can start to cancel denominators. Whether
  that happens is the next question. It needs rank ≥ 4 and a smarter evaluation (theta products, not brute-force
  sums).

## What this says about N3

- **The rank-2 analogue of HTH-1 confirms its conclusion one rank up.** A bare Hermitian theta function is not a
  kernel of the (B) form. This holds for every determinant tested (1, 2, 4, 5) and every basis direction tested.
- **This is not evidence against the argument.** The construction's kernels are theta *lifts* between groups of
  large rank, with minors and level structure. The explainer does not claim that bare lattice thetas have the
  form.
- **It sharpens what (B) asserts.** The kernels must be something other than plain theta series in the natural
  normalisation: a different normalisation of the variables, a lift that changes the slice, or high rank with
  design-like cancellation of the low degrees. Which of these the source uses is part of the material taken from
  it without proof (Loc.AdmB).
