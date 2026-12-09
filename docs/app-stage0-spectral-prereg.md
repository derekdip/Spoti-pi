# Applications Stage 0 #3: recurrence/number-field multipliers vs the spectral test (pre-registration)

Written before any spectral-test computation.

## Setting
- Generator: an LCG x_{k+1} = a·x_k mod m with prime m.
- Dual lattice in dimension t: L*_t = {h ∈ Z^t : Σ h_i a^i ≡ 0 mod m}. It has determinant m.
- Spectral test: ν_t is the Euclidean length of the shortest nonzero vector of L*_t.
- Normalized figure: f_t = ν_t / (γ_t^{1/2} m^{1/t}), where γ_t is Hermite's constant (exactly known for
  t ≤ 8). So f_t ≤ 1.
- Score: S(a) = min_{2≤t≤8} f_t. This is the standard figure of merit (Knuth; L'Ecuyer; Steele–Vigna).
- Moduli: m₁ = 2³¹ − 1 and m₂ = 2⁶¹ − 1.

## The idea being tested
The plastic lattice used a recurrence, so its multiplier is a root of a small polynomial (x³ − x − 1).
- If a is a root mod m of a polynomial f of degree k with small coefficients, then L*_t for t ≤ k sits
  inside an ideal of Z[x]/(f). Field geometry then bounds ν_t from below. This is a structural guarantee
  that random search does not have.
- The price: the coefficient vector of f is a vector of length about ‖f‖ in L*_{k+1}. So f_{k+1} is tiny.
- Hence, for the score S, only degree k ≥ 8 can work. Roots of x⁸ + 1 have multiplicative order 16 and are
  excluded. We require a to be a primitive root mod m, i.e. full period.

## Checks (thresholds fixed now)
**C0 (validation).**
- fpylll-based ν_t equals brute-force enumeration on 500 random (a, m), with m < 2000 prime and t ∈ {2, 3, 4}.
- MINSTD (a = 16807, m = 2³¹ − 1): ν₂² = 16807² + 1 = 282 475 250.
- C0 must pass, or nothing else is reported.

**C1 (low-degree rules, direct use).** Candidates:
- golden a = round(m/φ);
- plastic: roots of x³ − x − 1 mod m, and round(m/θ);
- tribonacci: roots of x³ − x² − x − 1.

GO-C1 iff some candidate has S ≥ the best S among N = 10⁴ random primitive-root multipliers, at both m₁ and m₂.
**Prediction: fail.** f_{k+1} collapses for roots; round(m·x) controls only t = 2.

**C2 (degree-8 number-field multipliers).** Candidates:
- a = primitive-root roots mod m of monic degree-8 polynomials, with coefficients in {−1, 0, 1} and
  constant term ±1;
- polynomials drawn at random, irreducibility not required;
- collect the first 10⁴ such roots.

Compare with 10⁴ random primitive-root multipliers. GO-C2 iff **both** of the following hold, at both moduli:
- best S(roots) ≥ best S(random) + 0.02;
- median S(roots) > median S(random).

**Prediction: weak or no advantage.** The t = 8 guarantee is real but does not control t < 8. Prior about
50/50 on the median, and below 30% on the best-of gap.

**Overall GO iff C1 or C2 passes.**

## Context check (reported regardless)
Compare our best S with published tables (L'Ecuyer 1999; Steele & Vigna 2021). Even with a GO, the
application only matters if structure buys something search does not: better scores per unit of search,
or a provable lower bound.
