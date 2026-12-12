# Corners of the stable norm on one-holed tori (answering Sorrentino–Veselov §5 beyond the cusp case)

> **CORRECTION (prior art found after the first version of this note).**
> C. O'Sullivan, *Patterns in the Markov numbers and their generalizations*, arXiv:2609.14149
> (12 Sep 2026), proves items (1), (2), (4) and (5) below **for every real D = μ**, in the
> language of Markov trees. Specifically:
> * the encoding function Φ (= our ψ = L) is convex for D < 4, linear at D = 4 and concave for
>   D > 4 (Thm 1.1);
> * the one-sided derivatives at each rational are his eq. (4.9), and the jump formula
>   q log((u² − D)/(u² − 4)) is Prop 4.6;
> * the quadrant product identity is **exactly** Thm 9.14 (Hines extended to all D);
> * fast series give Φ' at irrationals (§8).
>
> He also builds on Doan–Li–Nguyen (arXiv:2605.14574), who show that McShane–Rivin's
> "infinitely flat at irrationals" claim fails in general.
>
> What survives as possibly new:
> * the reading of these numbers as staircase plateaus for the lower spectral radius (μ < 4) and
>   the joint spectral radius (μ > 4);
> * the dimension-0 statement (6), which we did not find in O'Sullivan, Hines or Gaster;
> * the explicit a-family value (3), which is a one-line specialization;
> * the identification with the homology/stable norm for cone angle 2π/k (via the paper's
>   `thm:discrete`).
>
> The sections below are kept as written, apart from this banner. Their novelty claims for (1),
> (2), (4) and (5) are **withdrawn**. `paper/ordering.tex` now cites O'Sullivan, Hines, Gaster,
> Sorrentino–Veselov and Doan–Li–Nguyen at `prop:kink` and in the staircase remark.

Status: the statements below are **consequences of results already proved in `paper/ordering.tex`**
(`prop:kink`, `thm:lsr`, `cor:lsrdim`, `thm:discrete`/`cor:iff`), plus a dictionary. The
punctured-torus case (δ = 0) is **known**: Hines 2020 for every punctured torus, Gaster 2021 for
the modular one. Numerical checks: `poc/ordering/stable_norm/corners_check.py`, log in the commit
message. Labels: *proved* = follows from the paper; *known* = in the literature;
*observed* = numerical only.

## The question

Sorrentino and Veselov (arXiv:1707.03901, Nonlinearity 32 (2019)) relate Fock's function
ψ(p/q) = (1/q)·arccosh(3m(p/q)/2), where m(p/q) is a Markov number, to the stable norm of the
modular punctured torus. They do the same for one-holed tori via an a-family. Their §5 asks:

> Can we make [the corners] more quantitative? What can we say about the left and right
> derivatives of Fock's function at rational points, in particular at the symmetry point x = ½?
> … Can we compute the derivatives of Fock's function at quadratic irrationals x?

**Prior answers.** Hines (arXiv:2001.05557, 2020) covers every once-punctured torus. He gives
the one-sided derivatives at each rational, the jump exp(ψ'₊ − ψ'₋) = coth^{2q}(ℓ/2),
differentiability at irrationals, and an infinite-product identity. Gaster (arXiv:2107.13499,
2021) gives the modular case and uses it for the Markov ordering. We found no treatment of tori
with a geodesic boundary (δ > 0) or of cone points. In particular, Sorrentino–Veselov's own
one-holed a-family (their Theorem 3) has no corner values in the literature. Hu–Tan's
one-holed identity (arXiv:1402.1573) is of dilogarithm type and does not cover this.

## Dictionary

Let A, B ∈ SL₂(ℝ) be the holonomy of standard generators. Traces (a, b, c) = (tr A, tr B, tr AB),
all > 2. Then
μ = a² + b² + c² − abc = 2 + tr[A,B] = 2 − 2cosh(δ/2),
where δ is the boundary length: δ > 0 for a geodesic boundary, δ = 0 for a cusp, and δ = iθ for a
cone point of angle θ.

For x ∈ [0,1], write ψ(x) = L(x), the paper's per-letter function, with x the B-fraction. At
x = p/q we have L = (1/q)·arccosh(z/2), where z = tr C_{p/q} and C_{p/q} is the Christoffel
word. Fock's ψ is the case (a, b, c) = (3, 3, 6). Sorrentino–Veselov's ψ_a is the case
(a² + 2, a² + 2, 4a² + 2), with μ = 4 − 4a⁶.

**Stable norm.** ½‖(1−x)[A] + x[B]‖_s = ψ(x) whenever every homology class is minimized by the
positive (Christoffel) word. The paper proves this happens iff μ ≤ 0 or θ = 2π/k (`thm:discrete`,
`cor:iff`). For μ ≤ 0 this recovers McShane–Rivin's description; for θ = 2π/k it is the orbifold
version. For other cone angles the statements below still hold for ψ (the positive-word
function), but ψ is then not the homology norm.

## Theorem C (proved for all μ < 4; known for δ = 0)

Let p/q ∈ (0,1) have Farey parents a'/b' < c'/d', with Christoffel words X, Y. Put C = XY,
z = tr C, ℓ = 2 arccosh(z/2), r = e^{ℓ/2} = ρ(C).

1. **One-sided derivatives** (Hines's form, now for every δ):
   ψ'(p/q⁺) = q·log((tr Y·r − tr X)/(r − r⁻¹)) − d'·log r,
   ψ'(p/q⁻) = b'·log r − q·log((tr X·r − tr Y)/(r − r⁻¹)).
2. **Corner size:**
   ψ'(p/q⁺) − ψ'(p/q⁻) = q·log((z² − μ)/(z² − 4))
                       = q·log((cosh ℓ + cosh(δ/2))/(cosh ℓ − 1)).
   For δ = 0 this is 2q·log coth(ℓ/2) (Hines). For a cone of angle θ, use cos(θ/2) in place of
   cosh(δ/2).
3. **Symmetric point** (Sorrentino–Veselov's question at x = ½). If a = b, then ψ is symmetric
   about ½ and ψ'(½±) = ±log((c² − μ)/(c² − 4)). Two cases:
   * Fock / Markov (3, 3, 6): **ψ'(½±) = ±log(9/8)**.
   * Sorrentino–Veselov a-family: **ψ_a'(½±) = ±log(1 + a⁴/(4(a² + 1)))**. This is new for
     a ≥ 2; a = 1 recovers log(9/8).
4. **Complete locking / product identity** over one quadrant:
   ∏_{p/q∈(0,1)} ((z_{p/q}² − μ)/(z_{p/q}² − 4))^q
     = ρ_A²·ρ_B²·√(a²−4)·√(b²−4) / ((c·ρ_A − b)(c·ρ_B − a)).
   For δ = 0 this is one quadrant of Hines's product. For δ ≠ 0 it is a one-holed or cone
   analogue that we have not found stated.
5. **Irrationals.** ψ is differentiable exactly at the irrationals, and ψ' is a pure jump
   function: ψ'(x) = ψ'(0⁺) + Σ_{p/q < x} (corner at p/q). Corners decay like
   q·(4 − μ)/z² ≤ C·q·κ^{−2q}. So truncating at denominators ≤ Q gives an error exponentially small in Q,
   and in practice convergence along continued-fraction convergents is extremely fast.
6. **Dual unit ball** (proved; not found stated even for δ = 0). In the sector between [A] and
   [B], the boundary of the dual (Mather α-function) unit ball consists of:
   * countably many flat segments, one per simple closed geodesic, whose sizes are the corners
     in (2);
   * a residual set of extreme points with Hausdorff dimension 0 and zero length.
   This is `cor:lsrdim`(1) read through the Legendre transform. The failure set T_∞ of the
   lower-spectral-radius staircase *is* this residual set.

*Proof.* (1)–(2) and (4)–(5) are `prop:kink` and `thm:lsr` applied to the pair (A, B). A
pair with all traces > 2 and μ < 4 is crossing. (3) is (2) plus the symmetry X ↔ Y of the
character when a = b. (6) is `cor:lsrdim`(1). The stable-norm reading uses `thm:discrete`/`cor:iff`.
For the a-family, z = 4a² + 2 and μ = 4 − 4a⁶ give
(z² − μ)/(z² − 4) = (16a⁴ + 16a² + 4a⁶)/(16a⁴ + 16a²) = 1 + a⁴/(4(a² + 1)). ∎

## Quadratic irrationals (observed)

Along continued-fraction convergents, chord slopes stabilize to 40 digits by q ≈ 50. For Fock's ψ
at x* = (3 − √5)/2:
ψ'(x*) = −0.120539325799384216699055073116…
For (a, b, c) = (5, 4, 3) at the same slope: −1.129728138848028571003372917157…

An integer-relation search (mpmath `identify`) over combinations of log 2, log 3, log 5, log 7,
log 13, log φ, log(1+√2), log(3+√5), log(3+2√2) and log √d found **no closed form**. The
honest answer to Sorrentino–Veselov's last question is therefore: an explicit series (5) that
converges extremely fast; no closed form is known.

## Checks (`corners_check.py`, mpmath 60 digits)

* **K1 corner formula**, against difference quotients along Christoffel words at 7 rationals:
  relative error ≤ 4·10⁻⁴⁹. Tested on (3,3,6) with μ = 0; (3.2,3.2,3.2) with μ = −2.05,
  δ = 2.66; (5,4,3) with μ = −10, δ = 4.96; and the cone case (2.3,2.6,2.5) with μ = 3.35,
  δ = 4.62i.
* **K2 one-sided derivatives (1):** absolute error ≤ 2·10⁻⁵⁷.
* **K3 a-family at x = ½,** for a = 1, 2, 3, 5 (μ down to −62496): agreement to 15 printed digits.
* **K4 product identity:** gap 6·10⁻²⁹ (μ = 0), 4·10⁻¹⁵ (μ = −10), 9·10⁻¹⁷ (μ = −2.05) at
  q ≤ 40.
* **K5 homology minimality,** checked independently of the paper's proof. Over all cyclically
  reduced words in A^{±1}, B^{±1} of length ≤ 10, the minimum |tr| in each class (m, n) ≥ 0 is the
  Christoffel trace (a power of it if gcd > 1). Result: 0 violations in 3 × 65 classes, for
  μ = 0, −2.05, −10.

## What is new, honestly (superseded: see the correction at the top)

* δ = 0 (punctured tori): everything in (1), (2), (4) and (5) is Hines 2020, and Gaster 2021 in
  the modular case. The value log(9/8) at x = ½ follows from either. We add (6), which we
  did not find.
* δ > 0 (one-holed tori, including Sorrentino–Veselov's a-family) and cone angle 2π/k: (1)–(6)
  appear new as stated. Hines's method plausibly extends, since only the step
  "4 = (t̂ − t)(t̂ + t̃)" uses μ = 0 and it becomes 4 − μ. So this is a natural but unrecorded
  generalization, and the contribution is the uniform formula, not a new technique.
* Literature check: two web searches and direct reads of Sorrentino–Veselov, Hines and Hu–Tan.
  Gaster was read during the earlier survey. Papers citing Hines were not enumerated, so a
  later one-holed version cannot be ruled out.
