# Co-parallel mirror: maximizing measures and the joint-spectral-radius staircase

Status: **proved** (items marked *cited* rely on Gao 2025 / Jørgensen–Smith 1990 rather than on
an argument given here). Numerical checks:
`poc/ordering/unified/coparallel_staircase_check.py`. Builds on `docs/unified-swap-proof.md`
(the unified swap theorem) and mirrors §§`sec:erg`, `sec:lsr` of `paper/ordering.tex`.

## The one-paragraph version

For a crossing pair (μ < 4) the paper shows: balanced (Christoffel/Sturmian) words are the
*cheapest* products, and the *lower* spectral radius of {A, tB} is a complete devil's staircase
whose step at p/q has log-length q·log((z²−μ)/(z²−4)), z = tr C_{p/q}. The unified swap theorem
says the trace moves with the sign of μ − 4 under every balancing swap, so for a co-parallel pair
(μ > 4) balanced words are the *most expensive* products. Running the paper's ergodic and
staircase arguments with every inequality reversed gives the same picture for the *joint* (upper)
spectral radius, with **the same plateau formula, now with |·|**:

  plateau length at p/q = q·log((z² − 4)/(z² − μ)),  z = tr C_{p/q},  for every co-parallel pair.

So one formula, q·|log((z²−μ)/(z²−4))|, describes both staircases; which radius it governs is
decided by the sign of μ − 4.

## Setting

(A, B) hyperbolic in SL₂(ℝ) with positive traces and no common fixed point. Normal form (model 2):
in the basis (attracting eigenvector of B, attracting eigenvector of A), after scaling,
A ∝ [[x,0],[1,1]], B ∝ [[1,S],[0,y]], x,y ∈ (0,1), c = (1−x)(1−y), and
μ − 4 = S·T/(xy), T = S − c.

### Lemma 0 (configuration from S; proved)
Directions mod π: b₊ = 0, a₊ = π/2. The repellers are a₋ ∝ (−(1−x), 1) and b₋ ∝ (−S, 1−y).
* S < 0: b₋ lies in (0, π/2), between the attractors: **anti-parallel** (attractors separated by
  a repeller on both sides).
* 0 < S < c: order b₊, a₊, b₋, a₋, alternating: **crossing** (μ < 4).
* S > c: order b₊, a₊, a₋, b₋ (tan of the angle past π/2 is 1−x for a₋ and S/(1−y) for b₋):
  attractors adjacent and repellers adjacent, **co-parallel** (μ > 4).

Also tr(AB) − ½ tr A tr B (in SL₂ scaling) = (S − c/2)/√(xy). Hence
**co-parallel ⇒ tr AB > ½ tr A tr B.** (This matches Laskawiec's R_copar condition.)

### Lemma 1 (uniform hyperbolicity; proved)
For co-parallel (A, B) the closed arc I from just past b₋ through b₊ = 0 and a₊ = π/2 to just before
a₋ contains both attractors in its interior and no repeller, so A(I), B(I) ⊂ int I. Everything in
Lemma `lem:uh` of the paper follows verbatim: continuous equivariant direction u, χ(ν) = ∫φ dν,
χ affine and weak*-continuous, bounded distortion ρ(W) ≥ c₀‖W‖, ‖W₁W₂‖ ≥ c₀‖W₁‖‖W₂‖,
‖W‖ ≥ c₀κ^{|W|}. Every product W has tr W > 2.

### Lemma 2 (pairs of products stay co-parallel; proved)
If X, Y are products of A, B with (X, Y) a basis of F₂ (e.g. Christoffel words of Farey
neighbours), then (X, Y) is co-parallel. Proof: both preserve I, so their attractors lie in int I
and their repellers outside I; hence the attractors are adjacent. μ is a Nielsen invariant, so
μ(X,Y) = μ(A,B) > 4 rules out crossing. By Lemma 0, (X, Y) is co-parallel.

## Results

Notation as in the paper: Σ = {A,B}^ℤ, f(ν) = ν{x₀ = A}, S_α the Sturmian measure of slope α,
L(α) = χ(S_α), and for α = m/N, χ(S_α) = (1/N) log ρ(C_{m,N−m}).

### Theorem E (maximizing Sturmian measures; proved; also Gao Thm 1.1)
For co-parallel (A, B) and every invariant ν: χ(ν) ≤ L(f(ν)). Thus L(α) = max{χ(ν) : f(ν) = α},
and L is concave and continuous.

*Proof.* Same as `thm:erg`, with the inequality reversed. The only issue is that the swap theorem
gives "Christoffel words maximize trace at fixed (m, n)" with a clean proof only for
gcd(m, n) = 1, via the lem:exist chain. We avoid gcd > 1 as follows. Let ν_W be periodic on a word
W with m letters A out of N, n = N − m ≥ 1. For k a multiple of n, set W_k = W^k A. Its letter
counts (km+1, kn) are coprime: any common prime divides n, but km + 1 ≡ 1 mod every prime of n.
So (1/(kN+1)) log ρ(W_k) ≤ L((km+1)/(kN+1)). As k → ∞, ν_{W_k} → ν_W (weak*). By continuity
of χ and of L (Lemma 1 and `lem:sturm`), χ(ν_W) ≤ L(m/N). (If n = 0, then W = A^N and there is
nothing to prove.) Periodic measures are dense, which gives the general ν. Concavity follows by
mixing two Sturmian measures. ∎

### Lemma S (strict concavity; proved)
For Christoffel words X, Y of Farey neighbours: ρ(XY) > ρ(X)ρ(Y). Hence L is strictly concave.

*Proof.* Let x, y, z = tr X, tr Y, tr XY, s = ρ_Xρ_Y + (ρ_Xρ_Y)⁻¹, s' = ρ_X/ρ_Y + ρ_Y/ρ_X.
Fricke: f(z) = 0 with f(w) = (w−s)(w−s') + 4 − μ, so (z−s)(z−s') = μ − 4 > 0. By Lemma 2 and
Lemma 0, z > xy/2 = (s+s')/2 > s' (s − s' = (ρ_X − ρ_X⁻¹)(ρ_Y − ρ_Y⁻¹) > 0). So z − s' > 0,
hence z > s, i.e. ρ(XY) > ρ_Xρ_Y. ∎

(Crossing case, for comparison: (z−s)(z−s') = μ − 4 < 0 puts z strictly between s' and s.)

### Proposition P (plateaus and complete locking; proved)
For co-parallel (A, B) and p/q ∈ (0,1) in lowest terms, with z = tr C_{p,q−p}:
1. L'(p/q⁺) − L'(p/q⁻) = q log((z² − μ)/(z² − 4)) < 0.
2. L'(0⁺) = log g^B_A − log ρ_B and L'(1⁻) = log ρ_A − log g^A_B, where
   g^X_Y = (tr XY − tr Y/ρ_X)/(ρ_X − ρ_X⁻¹).
3. Complete locking: Σ_{p/q} q log((z²−4)/(z²−μ)) = L'(0⁺) − L'(1⁻).

*Proof.* (1) and (2) are the algebra of `prop:kink` verbatim. It uses only the Christoffel tree,
the Perron projector, Fricke, and one-sided derivatives of a convex or concave function. The
logarithms are defined because g^C_X, g^C_Y > 0 by bounded distortion. That gives z² > μ.

(3) The telescoping is unchanged, with R(I) = L'(c/d⁻) − L'(a/b⁺) ≤ 0 and ε = s − z =
(4 − μ)/(z − s') < 0. Now z ρ_Y − x = N + ρ_Y|ε| with N = ρ_Xρ_Y(ρ_Y − ρ_Y⁻¹), so
|R(I)| ≤ d·ρ_Y|ε|/N + b·ρ_X|ε|/N'. With both parents long, z − s' ≥ (c/2)ρ_Xρ_Y by bounded
distortion. That gives |R(I)| ≤ C q κ^{−2q}. This is the same bound as in the crossing case, and
is actually easier, since no lower bound on zρ_Y − x is needed. The short-parent case uses
one-sided continuity of L'^± for concave L. ∎

### Theorem J (JSR staircase; proved)
Let (A, B) be co-parallel, 𝖠_t = {A, tB}, and τ = log t. Then
log ρ̂(𝖠_t) = max_α Ψ_t(α), where Ψ_t(α) = L(α) + (1 − α)τ is strictly concave, with a unique
maximizer α*(t).
1. α* = 1 for τ ≤ L'(1⁻) and α* = 0 for τ ≥ L'(0⁺). In between, t ↦ α*(t) is a continuous
   nonincreasing surjection onto [0, 1], equal to p/q exactly on a closed interval of
   log-length q log((z²−4)/(z²−μ)).
2. Complete devil's staircase: these intervals have full total length. 𝖠_t has the
   finiteness property iff α*(t) is rational, and then the Christoffel word of slope α*
   attains ρ̂.
3. The failure set T_∞ is uncountable (one point per irrational α), Lebesgue-null, nowhere
   dense, and of Hausdorff dimension 0. On the open set of pairs (sA, tB) with (A, B)
   co-parallel, finiteness holds on an open dense set of full measure.
4. L is differentiable exactly at irrationals, and L' is a pure jump function.

*Proof.* As `lem:lsrfin`, `thm:lsr` and `cor:lsrdim`, using Theorem E, Lemma S and
Proposition P. The one place the paper used *uniqueness* is not needed for 2–3. If α* is
irrational, then every product W has rational frequency r ≠ α*, so
(1/|W|) log ρ(W) = χ(ν_W) ≤ Ψ_t(r) < Ψ_t(α*). ∎

### Cited, not reproved here
* **Uniqueness of the maximizing measure:** χ(ν) = L(f(ν)) ⇒ ν = S_{f(ν)}, in particular at
  irrational α*. The paper's proof (`thm:muniq`) uses the crossing-only local gain lemma, and
  diamond submodularity flips sign here. Cite Gao Thm 1.1 (balanced pairs ⊇ co-parallel
  hyperbolic pairs).
* **"Exactly the Christoffel word"** for products with gcd(m, n) > 1: cite Jørgensen–Smith
  Thm 5-4 or Gao Thm 3.2. For gcd = 1 it is the unified swap theorem.

## What is new versus known

* The maximizing Sturmian picture for co-parallel pairs (Theorem E, uniqueness) is **known**:
  Jørgensen–Smith, Gao. Here it is a corollary of the same swap identity that gives the
  minimizing side.
* Qualitative JSR staircases are known for an open class of positive pairs (Jenkinson–Pollicott)
  and for one family with Hausdorff-dimension-0 irrational set (Morris–Sidorov).
* **Apparently new:** the closed-form plateau length q log((z²−4)/(z²−μ)) for every co-parallel
  pair, complete locking, and dimension 0 of the failure set for every co-parallel pair. Also
  new is the observation that one formula, |q log((z²−μ)/(z²−4))|, governs the lower radius for
  μ < 4 and the joint radius for μ > 4. The novelty check is limited to the literature survey
  (`reports/Sturmian optimality…`). Morris–Sidorov's implicit plateau description has not been
  compared against this formula.

## Numerical evidence

`coparallel_staircase_check.py` (mpmath, 50 digits; 400 digits for strict concavity deep in the
tree) covers 8 random conjugated co-parallel pairs, μ from 4.0001 to 125.
* Classification: attractors adjacent and tr AB > ½ tr A tr B, 8/8.
* Plateau formula against difference quotients along X^kY at 7 rationals: worst relative error
  3·10⁻⁴¹.
* Strict concavity on the Christoffel tree to depth 8: 8/8. At 50 digits one pair *appeared* to
  fail. That was rounding: traces ~10²⁹, relative gap ~10⁻⁶². At 400 digits the gap is positive
  everywhere.
* Complete locking: plateaus with q ≤ 30 fill the range to within 1.1·10⁻⁵ (relative) for
  the six pairs with μ ≥ 4.09. Near μ = 4 convergence is slow (μ = 4.017: 99.6% filled;
  μ = 4.0001: 90%), the same phenomenon as in the crossing case.
* Brute force over all words of length ≤ 12 (≤ 14 in an earlier run for μ = 4.5625, at three t
  values in each of the plateaus 2/5, 1/3, 3/4) selects the predicted Christoffel word, and the
  predicted value Ψ_t(p/q) agrees to all printed digits.

## Not covered

Anti-parallel pairs (S < 0, μ > 4) have no invariant arc, so they are not dominated. One example
(μ = 4.225) had the balanced word on top numerically. The swap theorem does not apply there
(S < 0), and no claim is made.
