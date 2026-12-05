# HTH-2: can a rank-2 Hermitian theta over Z[i] have the kernel form of (B)? Predictions (before the code runs)

## The β-free necessary condition (our derivation)

- **The condition.** If a kernel has the form Θ(e·L(T)) = U(T)·exp(±Σβ(L(T))) with U ℓ-integral, then setting
  every site-1 variable to 0 kills β, by (B3). So the site-0 slice Θ(e·L(T0), 0) = U(T0, 0) is ℓ-integral.
- **Why it survives a change of basis.** For a change of Z[i]-basis A of the lattice, g(AZ) = [A]_G(g(Z)), with
  [A]_G integral: the height-two group is a formal Z_ℓ[i]-module (Lemma Le14). So integrality holds in one basis
  if and only if it holds in every basis. Hence for every coordinate functional λ ↦ λ_1 of every basis, the
  one-variable series below must be ℓ-integral in the coordinate T, where z = e·L±(T):
  S(z) = Σ_{λ∈L} e^{−π h(λ)} e^{λ_1 z} / Σ_{λ∈L} e^{−π h(λ)}.
- **Normalisation.** As in HTH-1, z is measured in units of s/2 with s = ϖ/π. The rank-1 split case then gives
  S = exp(2M) = 1 + u⁴/6 + …, which fails.

## Lattices (rank 2, standard Hermitian form |x|² + |y|², determinant prime to 3)

| name | lattice | determinant |
|---|---|---|
| L1 | Z[i]², split | 1 (control: reduces to rank 1) |
| L2 | {x ≡ y mod (1+i)}, D4 as a Z-lattice | 2 |
| L3 | {x ≡ y mod 2} | 4 |
| L4 | {x ≡ i·y mod (2+i)} | 5 |
| L5 | {x ≡ 2y mod (2+i)} | 5 |

For each lattice, four coordinate functionals: λ1 = y, λ2 = (x − u y)/π, λ1 + λ2 and λ1 + iλ2.

## Checks (ℓ = 3)

- **Degrees 4 and 8.** These are pure: L± only enters from degree 9 on. They are insensitive to the unit e.
- **Degrees 12 and 16.** These test both signs L± and the twist e⁴ = −i. The relevant combinations are
  c12 ± (4/3)c4 and c16 ± (8/3)c8.
- **Exact identification.** Each normalised coefficient is computed to 120 digits. The real and imaginary parts
  are identified as algebraic numbers (minimal polynomial of degree ≤ 8 via PSLQ). 3-integrality is read off
  the minimal polynomial.

| id | prediction |
|---|---|
| P1 | L1 fails at degree 4 with c4 = 1/6 exactly for the functional y (the HTH-1 obstruction) | pass |
| P2 | every non-split lattice L2-L5 also fails at degree 4 or 8 in some functional | uncertain; lean pass. The 3 in 1/6 comes from 1/12 = 1/10 − 1/60, the Eisenstein value g2/240, which looks universal for Z[i]-lattices. Higher rank alone may not cure it, and the construction's kernels are lifts (with minors) between groups of large rank, not bare lattice thetas |
| P3 | if some lattice passes degrees 4-16 in all functionals for some sign and twist, it is the first candidate for a kernel of the (B) form beyond rank one; then test to degree 40 | exploratory |

If identification fails (no polynomial found), the case is reported as "unidentified", not as a pass or a fail.
