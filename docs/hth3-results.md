# HTH-3 results: E8 fails too, and the slice test reduces to the SRCH-1 obstruction

Predictions: `docs/hth3-prereg.md` (e2894ee), committed before the run. Code: `poc/stepanov/hth3.py` (200 digits,
degree 40; under 2 min). Log: `hth3.log`. Post-hoc rate check, not in the prereg: `hth3_rate.py` /
`hth3_rate.log`. That script imports `hth3.py`, so it reprints the main run's output before its own table.

## Results

All five roots give the same slice series (the E8 symmetry acts transitively enough). The coefficients are exact
rationals:

c4 = 0,  c8 = 4/63,  c12 = 8/4455,  c16 = 4/99225,  c20 = −136/1733106375,  …

| id | outcome |
|---|---|
| Q1 | **pass.** c4 = 0 for every root: E8 shells are 7-designs |
| Q2 | **fail of E8, as leaned.** c8 = 4/63 = 4/(3²·7). Degree 8 is below the first term T⁹/3 of L±, so no sign, unit or twist can help. Every one of the 40 combinations (5 roots × 2 signs × 4 units) fails first at degree 8 |
| Q3 | not reached |

## Post-hoc: the decay rate, and what the test really measures

**The bound.** Lemma 1 of §III.5 says U(g(Z)) has coefficients with valuation ≥ −(k − 1)ρ, with ρ = 1/(ℓ² − 1) =
1/8 at ℓ = 3. So any kernel of the (B) form must have slice coefficients with v_3(c_k) ≥ −(k − 1)/8. This version
does not depend on the coordinates, the sign or the unit.

**The measurement.**

| k | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| rank 1, Z[i]: v_3(c_k) | −1 | −2 | −4 | −5 | −6 | −8 | −9 | −10 | −13 | −14 |
| E8: v_3(c_k) | 0 (c4 = 0) | −2 | −4 | −4 | −6 | −8 | −8 | −10 | −13 | −12 |
| allowed: −(k − 1)/8 | −0.4 | −0.9 | −1.4 | −1.9 | −2.4 | −2.9 | −3.4 | −3.9 | −4.4 | −4.9 |

- **Both decay at about k/3, and the bound allows only k/8.** The violation grows linearly in k. E8's rank of 4
  and its design property change the decay rate by at most a few units.
- **Restated with factorials.** k!·c_k is the normalised k-th derivative of the slice, an integer up to powers of
  2 (SRCH-1/LIN-1). The bound says v_3(k!·c_k) ≥ v_3(k!) − (k − 1)/8 ≈ 3k/8: the full height-two divisibility
  γk. The observed values are v_3(k!·c_k) = 4 (rank 1) and 6 (E8) at k = 40, against the required ≈ 13.
- **So the β-free slice test is exactly the SRCH-1 obstruction, seen from the kernel side.** A theta function
  whose derivatives have Gaussian size does not have full height-two divisibility. Raising the rank of the
  lattice (1 → 2 → 4) does not change this.

## What this says about N3

- **Across HTH-1, HTH-2 and HTH-3, no bare Hermitian theta function of rank 1, 2 or 4 over Z[i] can be a kernel
  of the (B) form.** The deficiency is the same linear-rate deficiency every time, so it is structural, not a
  small-rank accident.
- **What the argument's kernels must do differently.** Theorem J needs divisibility only on the top row of a
  product of minors, applied to a theta *lift*: the lift's kernel, written in the formal-group coordinates of
  the relevant places, with frames and level structure. Our slice test applies to the kernel itself. Either:
  - the construction's kernels are not plain theta series (they are lifts or restrictions with a different
    local shape, and normalisations involving the auxiliary primes and levels); or
  - the "unit e" and the variable normalisation of Loc.AdmB differ from the period normalisation used here by
    a non-unit.
- **Which one it is cannot be settled from the explainer.** The form of the kernels (Loc.AdmB, OrbitThetaExpansion)
  is taken from the Lean development without proof or description.
- **This is the sharpest localisation we have reached.** The entire "both size and divisibility" content of the
  argument sits in the claim that the specific theta lifts, in specific coordinates, escape a deficiency that
  every plain theta function we have tested exhibits at a linear rate.
