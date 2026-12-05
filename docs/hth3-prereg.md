# HTH-3: the β-free slice test for E8 as a unimodular Z[i]-lattice of rank 4. Predictions (before the code runs)

## Object

- **The lattice.** E8 = D8 ∪ (D8 + (½)^8) in R^8, with complex structure J(x1, x2, …) = (−x2, x1, −x4, x3, …).
  J preserves E8 and J² = −1, so with z_j = x_{2j−1} + i x_{2j}, E8 is a Z[i]-lattice in C^4. Its Hermitian form
  |z|² = x·x makes it unimodular: its Hermitian dual is E8 itself.
- **The slice series.** Exactly as in HTH-2: S_y(z) = Σ_{λ∈E8} e^{−π|λ|²} e^{ℓ_y(λ) z} / Σ e^{−π|λ|²}, with
  ℓ_y(λ) = Σ_j z_j(λ)·conj(z_j(y)). For a root y (norm 2, hence Z[i]-primitive), ℓ_y is a coordinate functional of
  some Z[i]-basis. z is measured in units of s/2, with s = ϖ/π.
- **Evaluation.** e^{ℓ z} factors over the 8 real coordinates. The parity condition is imposed by
  ½(1 + (−1)^{Σx}). So S is a sum of four products of one-dimensional theta series, expanded to degree 40 at 200
  digits.
- **Roots tested:**
  - y1 = (1, 1, 0^6), i.e. z = (1+i, 0, 0, 0);
  - y2 = (1, 0, 1, 0^5), i.e. z = (1, 1, 0, 0);
  - y3 = (1, 0, −1, 0^5);
  - y4 = (½)^8;
  - y5 = (1, 0^6, 1), i.e. z = (1, 0, 0, i).

## The test

- **Composition.** T-coefficients of S(e·L±(T)) up to degree 40, with L±(T) = T ± T⁹/3 and e⁴ = c ∈ {1, −1, i, −i}.
- **Pass condition.** A (root, sign, c) passes if every coefficient up to degree 40 is 3-integral. Coefficients are
  identified exactly (PSLQ, degree ≤ 4, real and imaginary parts).
- **Pass condition for the lattice.** All five roots must pass for some common (sign, c). The (B) form has one
  sign and one unit for the kernel.

## Predictions

| id | statement | prediction |
|---|---|---|
| Q1 | c4 = 0 for every root (E8 shells are spherical 7-designs, and ℓ^4 is harmonic) | pass |
| Q2 | c8 ≠ 0 for some root; degree 8 < 9, so L cannot help there, and E8 fails if c8 has a 3 in its denominator | uncertain; lean fail (D4 had c8 = 1/252) |
| Q3 | if c8 is 3-integral, the first failure (if any) is at degree ≥ 12, where T⁹/3 starts to act. Report the first failing degree per (sign, c) | exploratory |
