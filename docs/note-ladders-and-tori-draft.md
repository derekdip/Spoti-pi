# Draft note: two-section ladders, the Markoff cubic, and an ordering theorem

*Draft written overnight from the Stage 0 #4 and #5 results. Not yet checked line by line; the claims below
cite the runs that support them.*

## 1. Setting
**Sections and chains.**
- A two-port ladder is built from two section types with transfer matrices A, B ∈ SL₂(R).
  - Lumped LC sections, mass–spring cells and uniform layers are all of this form, after a real similarity.
- A chain of a sections A and b sections B, in a cyclic order w, has stopband attenuation per section
  γ(w) = arccosh(|tr w|/2)/(a + b).
- Every chain trace satisfies the Fricke relation
  tr²A + tr²B + tr²AB − trA·trB·trAB = μ = 2 + tr[A, B].

**Physical values of μ** (closed forms, Stage 0 #4 and #5):
- **Lumped LC:**
  μ − 4 = ω⁴[(C_A L_B − C_B L_A)² + ω²·L_A L_B C_A C_B·(C_A − C_B)(L_A − L_B)].
  This takes **both signs**.
- **Mass–spring:** the same form with m ↔ L and 1/s ↔ C.
- **Uniform layers** (optics, acoustics, uniform lines):
  μ − 4 = (n₁² − n₂²)² sin²δ₁ sin²δ₂/(n₁²n₂²) ≥ 0.
  The same holds for evanescent and mixed layers.

## 2. Ladders as hyperbolic tori
- When μ < 0 and tr A, tr B > 2, the pair (A, B) is the holonomy of a hyperbolic one-holed torus. Its boundary
  length is ℓ, with 2cosh(ℓ/2) = 2 − μ.
- The attenuation of the periodic chain built on the Christoffel word of p/q is half the length of the
  corresponding simple closed geodesic.
- Consequently, attenuation as a function of composition is the stable norm N(1−α, α).

**Kink law.** At every rational composition, γ′(α) jumps by (#A + #B)·g, where g = log((c² − μ)/(c² − 4)).
- Verified to 10⁻⁵⁰ in 12/12 cases.
- A direct 2·10⁶-section Fibonacci chain agrees to 1.6·10⁻⁷.
- Near passbands (μ > 4) the law persists wherever c² > μ, with concave kinks. It fails for 4 < c² < μ.

## 3. Ordering theorem
Let A, B ∈ SL₂(R) with tr A, tr B > 2, and let C(a, b) be the Christoffel word.
- **(i) Co-parallel, μ > 4, det(AB − BA) < 0:** C(a,b) maximizes |tr| over all words of composition (a, b).
  This is Jørgensen–Smith, Duke Math. J. 61 (1990).
- **(ii) Crossing, μ < 4, det(AB − BA) > 0:** C(a,b) minimizes |tr|.
  - Proof for μ < 0: on a hyperbolic one-holed torus, a closed curve is at least as long as the stable norm of
    its homology class, and that norm is realized by the simple geodesic (McShane–Rivin).
  - For 0 ≤ μ < 4: **conjecture**, supported by 0 exceptions in exhaustive tests (n ≤ 16), and by the
    absence of spurious local minima under adjacent swaps (`docs/ordering-crossing-notes.md`).
- **(iii) μ = 4:** all orders tie.

**Physical reading.** For the most transmission through a stopband with a fixed inventory of parts:
- *lumped* cells with μ < 4: interleave as evenly as possible;
- *layered* media (μ ≥ 4 always): cluster instead.

The effect is about 10% (shuffles) to about 30% (fully clustered) near band edges, and negligible deep in the
stopband.

## 4. Same dichotomy elsewhere (Stage 0 #6, #7)
**Two-population linear drug models.** The sign of det[M_A, M_B], computed from the rate matrices, decides
whether even alternation minimizes long-run growth.
- With shared switching rates, det = (p − q)²·bc ≥ 0, so even alternation is optimal.

**Quadratic optimization.** Plain GD steps are symmetric, so interleaving data sources is fastest. Heavy-ball
steps in the overdamped regime give det < 0, so interleaving is slowest.
- That effect is about 0.1%, and it does not survive in a real MLP.

## 5. Open
- Prove (ii) for 0 ≤ μ < 4.
- Literature: check Jørgensen–Smith's own paper for a crossing statement.
- Explain the concave-kink regime.
