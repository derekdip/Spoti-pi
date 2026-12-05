# HTH-1: does a twisted theta of Z[i] factor as U(X)·exp(±β) with U integral? Predictions (before the code runs)

## The declared pilot

- **Normalisation.** G(z, w) = e^{−zw/(2π)} Θ(z, w)/T0, with Θ(z, w) = Σ_{λ∈Z[i]} e^{−π|λ|² + λz + λ̄w}. Its coefficient
  of z^a w^b is s^{a+b} N_{a,b}/(a! b! 4^{a+b}), with N_{a,b} an integer (s = ϖ/π). This was checked to 1e-395 for
  a + b ≤ 20 (`poc/stepanov/hth_pilot.py`). Without the factor e^{−zw/(2π)}, powers of 1/π appear.
- **Coordinates.** In u = sz/2 and v = sw/2, G(u, 0) = exp(2M(u)) with M = log(σ/sl) of the lemniscate.

## The test (the proof's local form Θ = U(g(Z))·exp(±β), Rubinstein §III.5, (III.81))

- **Twist.** Use the curve coordinates of the twist c: u = c^{1/4} z0 at site 0, and at site 1 either v = c^{1/4} z1
  (identification V1) or v = c^{−1/4} z1 (V2).
- **β.** The twisted series of B4-1: β̃ = m(z0+z1) − m(z0) − m(z1), projected to a − ℓb ≡ 0 mod (q − 1).
- **Integrality condition.**
  U(X0, X1) = G(z0 = L+(X0), z1 = L+(X1)) · exp(∓β(L+(X0), L+(X1)))
  must have ℓ-integral coefficients.
- **Setting.** ℓ = 3, total degree ≤ 20, L+(X) = X + X^9/3.
- **Configurations.** c in {−i (good twist), 1 (control)} × {V1, V2} × {no β, exp(−β), exp(+β)}: 12 in all.

## Predictions

| id | statement | prediction |
|---|---|---|
| H1 | with c = −i, some configuration is 3-integral to total degree 20 | uncertain; lean fail. The argument's kernels are for lattices of high rank, with minors; a rank-1 theta may be too simple |
| H2 | every c = 1 configuration fails by total degree 20 | uncertain; lean pass (the c = 1 controls of B4-1 failed at degree 10-12) |
| H3 | the "no β" configurations fail for both c (Θ alone is not integral in the formal coordinate; SRCH-1 showed its divisibility is deficient) | pass |

For every configuration, the first non-integral monomial is reported. If H1 passes, the configuration that passes is
a candidate explicit model of the argument's kernel, to be tested to higher degree and at ℓ = 7.
