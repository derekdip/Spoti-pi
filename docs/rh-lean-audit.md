# The bigger picture: what the shortened Lean proof says about our divisibility deficit

This is a reading note, not an experiment, so there is no preregistration. Sources:

- **The Lean proof.** The shortened proof by Sernau and collaborators (github.com/lsernau/grh-lean, cloned 5 Dec 2026). I read the
  readable edition `grh/`: its README, `GUIDE.md`, `INDEX.md`, `Challenge.lean`, `comparator.json`, `src/Main.lean`,
  `src/Statements.lean`, and the module headers of the files named below.
- **The outline.** Rubinstein's *An outline of the shortened proof of RH*, v1.5.7, 29 Nov 2026 (`rh-outline.pdf`, 45 pp.).
- **What I did not do.** I did not build the Lean, which needs Lean v4.35.0 and Mathlib, and 1–2 h on 12 cores with 24 GB.
  Every statement below about Lean content is read from file heads and names. None of it was re-checked by a compiler
  here.

## 1. Trust status: what can and cannot be wrong

- **The theorems.** There are five top theorems. `riemannHypothesis : RiemannHypothesis` is Mathlib's own statement.
  The four GRH statements live in `Statements.lean`, which imports only Mathlib. Each top theorem is a hypothesis-free
  term (`New.zeta_zeros_on_line New.grh`, ...).
- **The independent check.** `comparator.json` permits only `propext`, `Quot.sound` and `Classical.choice`. It
  enables the independent kernel nanoda. Per the outline, Rubinstein, Sutherland and others ran it.
- **My grep of `grh/src`.**

  | pattern | hits |
  |---|---|
  | `axiom` declarations | 0 |
  | `sorry` | 0 |
  | `native_decide`, `implemented_by`, `@[extern]`, `unsafe`, `opaque` | 0 |
  | `admit` | only in comments ("any a, b admit an idempotent") |

- **The repo's own status line.** "The proof has passed machine checks only… No mathematician has read it through, and no paper
  comes with it."

**Correction to my earlier concern.** In the N3 dig I flagged that, per the explainer, the original's LinkG is proved for
the zero chain, and that (B) enters only through a structure field (`SumOverPrimesHypotheses.pdv`). I asked whether that
field is discharged non-vacuously. For a hypothesis-free theorem that uses only the three standard axioms, every such field
*must* have been instantiated with a proof. A vacuous discharge cannot reach `RiemannHypothesis` unless Mathlib's
statement or the kernel is wrong. So the concern was a gap in the explainer's account, not in the proof. That gap is
real for understanding, but it is not a soundness question.

The shortened proof's architecture also makes the "vacuous upper bound" worry structurally impossible. This is my reading
of the outline §§9, 12–14, not a line-by-line check:

- **Theorem A** is an upper bound on lifted vectors. Zero vectors would satisfy it trivially.
- **Theorem B** proves that translates of those same vectors span all but a 4/b² share of the target space.
- **Theorem C** bounds the Gram determinant of such a near-spanning family from *below*.

So the upper bound is applied to vectors that are independently forced to be independent and long. The GUIDE also flags
two places where nonvanishing is not shown:

- The seesaw identity "does not say that [the composite lift] is nonzero". This is harmless for the reason just given.
- The κ of the square identity "is not computed and is not shown nonzero". Per outline §14(2), the lower bound uses ratios
  Z(1)/Z(ξ) "in which the constant of the chain, which is not computed, cancels".

## 2. Our deficit is in the proof, by name

**What we found** (SRCH-1, HTH-1, HTH-2, HTH-3). Plain Hermitian theta functions of rank 1, of rank 2, and E8 at rank 4
all fail the slice form of hypothesis (B). Their derivatives fall short of full height-two divisibility. The rate is
v₃(c_k) ≈ −k/3 against the allowed −(k−1)/8, the same at every rank.

**What the shortened proof says.** It does not escape this deficit. It names it, and pays for it.

- **Outline §6.** The proof states the deficit outright: "Its derivatives are also less divisible than those of t: for
  the sigma function of the lemniscatic lattice the 401st derivative is divisible by 3⁴⁸, against 3¹⁵⁰ for the rate
  above."
- **The one-curve normal form.** `New/Derivatives/FormalGroup/Exponent.lean`, `CMLattice.exists_exponent_tsum`:
  - Some ϖ of valuation ρ_p = 1/(p²−1) gives θ(ϖz) = W(z)·exp(c_ϖ Ξ₁).
  - Here c_ϖ = ϖ^{p+1}/p, and W and Ξ₁ are p-integral.
  - Modulo π_p, Ξ₁ ≡ λ·Y^{p+1} with Y ≡ Σ_j z^{q^j} and λ a unit.

  So the entire non-integrality is one explicit exponential of a degree-(p+1) "coupling". The file credits earlier
  one-curve bounds to Bannai–Kobayashi(–Yasuda), "which are not used".
- **Why our tests had to fail.** In one variable, the coupling z^{p^e}·z couples z with itself, and nothing can cancel
  it. Our slice test set the partner variables to 0, which removes exactly the structure the proof uses to remove the
  coupling. So the failures in HTH-1, HTH-2 and HTH-3 are what the normal form predicts, at every rank. They do not
  bear on the proof.
- **Several variables.** `FormalGroup/ThetaProducts.lean`, `Parameters.exists_hasNormalForm`:
  - For a product of θ along a resolution of the identity (a Parseval frame), the Frobenius partner congruence
    (outline Lemma 6.1) does the work.
  - Modulo π_p, a p^e-th power at a place τ is complex conjugation at the partner place −p^e τ.
  - This turns the exponent into couplings Γ_e = Σ z_τ^{p^e} z_{−p^e τ}.
- **The count.** `Derivatives/Divisibility/Count.lean`. A linear substitution (products of minors) makes the relevant
  couplings divisible by π_p. Legendre's bound then applies, and the cost is a sum of `deductionTerm`s.

  Outline (12.14) gives the leading term. Removing the coupling at τ costs min(a/p^h, κ(−p^h τ)). The net gain is the
  **ramp**

      ( a/p^h − κ(−p^h τ) )₊ .

  This is the minor/ramp mechanism we reconstructed from the original in MIN-1 and the N3 note. The original's exceptional
  monomials and minors became the shortened proof's couplings and minors.

## 3. The deficit *is* the Riemann-hypothesis sum

This closes our thread. The ramps are not an error term around the prime sum. Summed, they are the prime sum.

The construction sets the weights κ = b = a/x on a sparse set Φ_b of places ≡ −1 (mod Q), and κ = a/x₁ elsewhere.
Outline (9.1)–(9.8), Lemma 9.1 and Proposition 9.2 then show:

- **The ramp count.** For n prime to q, the partner −nτ of τ ∈ Φ_a lands in Φ_b for exactly B₀ of the τ when
  n ≡ 1 (mod Q), and for none otherwise.
- **The resulting sum.** The guaranteed divisibility Σ_{τ∈Φ_a} s_fin(a, τ) equals Σ_n λ(n)·Σ_τ (a/n − κ(−nτ))₊.

  Here λ(n) = Λ(n)(1−χ_d(n)), the weight of the prime sum without the congruence condition. This is exactly
  a·B₀·Σ_{n≡1 (Q)} λ(n)(1/n − 1/x)₊, plus a term at scale x₁, plus constants.
- **The two-scale identity.** It follows that rem = a[B₀(R(x) − R(x₁)) + A₀R₁(x₁)].

So:

- The smoothing weight (1/n − 1/y) of S_d is the shape of the ramp.
- The cutoff at y = x is the partner's weight a/x.
- The restriction n ≡ 1 (mod Q) is the condition for the partner to land among the b-places.
- The factor 1 − χ_d (odd powers of inert primes only) is the set I_p° of exponents at which the Frobenius partner
  congruence carries a complex conjugation.

The "deficit" we kept measuring is the price of the partner coupling. The proof makes the partner cheap by choosing
small weights on sparse partners, and what is left over is literally R(x).

| our experiment | what it found | where it sits in the shortened proof |
|---|---|---|
| SRCH-1, HTH-1, HTH-2, HTH-3 | theta jets fall short of height two at a rate linear in k, at every rank | the exponential exp(c_ϖ Ξ₁) of the normal form (Exponent.lean); stated in outline §6 (3⁴⁸ vs 3¹⁵⁰) |
| B4-1 | the twisted β passes the one-variable (B4) test | the original's (B); replaced by the normal form |
| MIN-1, N3 budget | minors cap the linked cost; shortfall per linked derivative | `Count.lean` deduction terms; outline (12.14): cost min(a/p^h, κ(partner)) |
| LIN-1 | Chowla–Selberg period matches L′/L(1, χ) − γ | outline (12.9)–(12.10); `Lib/CM/ChowlaSelberg` |
| LEG-2, LEG-3, TRIG-1 | ⌊np/(p²−1)⌋ for lemniscate derivatives | outline Theorem 6.2, cited to the explainer; "attained in 99.6%"; `Derivatives/Sharpness` proves the multivariable bound is attained |
| RB-1 | error exponents, ε < 24/929 in the original | shortened parameters: m ∈ [√x, 2√x], r ≍ x⁵, ε < 1/100 (GUIDE §3) |

## 4. Where the new mathematics now lives

Non-blank Lean lines per folder of the readable edition (`grep -cv '^\s*$'`; total 113k with comments):

| folder | lines | content (from GUIDE and INDEX) |
|---|---|---|
| New/Spanning | 54,556 | Theorem B: second moment of Poincaré series, Bessel functions, Kloosterman sums, sieve |
| New/Congruences | 32,203 | Theorem C denominators: congruence numbers, Galois representations, Selmer and Euler-system bounds |
| New/UpperBound | 32,039 | seesaw identity, divisibility of the composite lift, Hecke repair at exceptional primes, sizes |
| Lib/Weil, Lib/Shimura, Lib/Adelic, Lib/DiscreteSeries, Lib/ClassField | 22k–30k each | background theories, often in a weaker form that suffices |
| New/Determinant | 20,025 | Theorem C: a twist per prime, the exchange identity, the norm of a chain |
| New/OneLift | 15,956 | one lift, Hecke L-values as squared norms |
| Lib/GaloisRep, Lib/PadicHodge, Lib/PadicComparison | 10k–18k each | Galois representations for most Frobenii, to any ℓ-adic accuracy |
| **New/Derivatives** | **11,123** | **all of the local divisibility: the normal form, couplings, the count, sharpness** |
| New/Reduction | 5,413 | analytic reduction, product formula for heights, the main inequality |

The local mechanism that all our experiments probed is about 4% of the development. Outline, "What is classical and what
is new":

> The mechanism of the local arithmetic … is classical too … The estimate that the proof needs, uniform in many
> variables and with explicit losses, is not a classical theorem; it is a result of the formal development. … What is
> new is the global object and its lower bound: Gram determinants of algebraic modular forms on unitary groups, built from
> iterated theta lifts, and Theorem C … Whether the proof can be simplified … is open.

And of the outline's own worked examples, it says: "nothing in them corresponds to Theorem C."

**N1–N6 remapped.** This is my mapping from `docs/rh-new-math.md` to the shortened proof.

| item | original | shortened proof |
|---|---|---|
| N1 | chain of lifts, multiplicity | kept: m ≍ √x lifts, gain linear and costs quadratic in m (outline §10) |
| N2 | linear-term match | kept: Chowla–Selberg (outline §7, §12) |
| N3 | kernels with (B) | replaced: the normal form plus couplings plus the count (§2 above) |
| N4 | Theorem G, uniform Galois cohomology | replaced: "the earlier Vandiver-type cohomology bound is avoided". Selmer bounds use Euler systems (Stickelberger, Kolyvagin) for odd classes and Taylor–Wiles-type auxiliary primes for even classes (outline §14(5)) |
| N5 | limit multiplicity with a rate | becomes equality of multiplicities between Y₀ and W_j (`Spanning/Multiplicities`, after Harris–Labesse and Labesse) |
| N6 | (H12), supply on windows | becomes Theorem B, the second-moment spanning theorem, now the largest folder |

## 5. What this means for continuing

- **The upper-bound side is understood.** Our toy experiments were circling the upper bound (Theorem A). That side
  is now explained end to end. The deficit is real, it is named in the proof, and it is what produces R(x). Further
  rank-k theta tests of the old (B) form would only re-find the normal form's exponential.
- **The open questions are B and C.** Is the second moment tight enough for Theorem B? Are the denominators in
  Theorem C bounded? These are where the length is, and where the outline says a simpler proof is open.
- **Concrete next options, by value.**
  1. **Check the normal form numerically.** Compute −log θ(ϖz) for a CM lattice at p = 3 and 7. Verify that its part in
     degrees ≡ p+1 (mod q−1), divided by c_ϖ, is integral and ≡ λY^{p+1}, and that W is then integral. This is a
     direct numeric check of the shortened proof's one new local theorem, and it would recover the 3⁴⁸ vs 3¹⁵⁰ figure.
  2. **Read Theorem C's statement in the Lean.** Read `New/Determinant/Twist/LongForms` and
     `TwistedLattice.covolume_add_index_nonneg`, and write up how the product formula with a twist per prime
     replaces "a nonzero integer is at least 1".
  3. **Build the Lean.** Build the compact edition and run `scripts/PrintAxioms.lean`. This would re-confirm the axiom
     list independently. It needs 24 GB and 1–2 h, which may exceed this container.
