# Theorem C: how the lower bound works

A reading note, with no experiment. Sources:

- **The Lean development.** I read the shortened Lean proof (`lsernau/grh-lean`, readable edition `grh/src`). Every
  lemma named below was read in its statement and proof outline.
- **The outline.** Rubinstein's outline, §§8, 9 and 14.
- **Not done.** Nothing here was compiled.

Follows `docs/rh-lean-audit.md`.

## 0. The one-line answer

The main term D·h of Theorem C is the same quantity that Theorem A charges, computed in the opposite direction:

| | archimedean size | divisibility at inert p |
|---|---|---|
| **Theorem A (upper bound)** | at most `jetSize(κ) = log κ! + κ log(M/Ω)` (Gaussian norm) | at least `primeSum(κ)` (normal form, ramps) |
| **Theorem C (lower bound)** | at least `jetSize(κ)` (exact norm formula for a lift of a Hecke character) | at most `primeSum(κ)` (test forms with small pairing; "the bound is attained") |

So h = mk · Σ_σ (jetSize − primeSum) is pinned from both sides. Theorem A then gets an extra gain of m·rem at the
a-places, which C never sees. Subtracting leaves m·rem ≤ error, which is the main inequality (M).

## 1. Heights, and the sign convention

`HeightLe c y` (`Reduction/Lattices/Heights`) is defined for a family y_ι, with one number for each prime ℓ and each
ι : ℂ ≃ ℚ̄_ℓ. It holds when some H ≠ 0 satisfies all of:

- log|σH| ≤ α for every automorphism σ of ℂ;
- ‖ι(H·y_ι)‖ ≤ ℓ^{h_ℓ} for every ι;
- α + Σ h_ℓ log ℓ ≤ c.

**Sign intuition.** Take a constant integer y and H = 1. Then the height is at most −Σ v_ℓ(y) log ℓ. So high
divisibility makes the height *negative*, and a large archimedean size of y (take H = 1/y-like) also pushes it
negative. For a constant family, the product formula gives height ≥ 0 for the constant 1
(`HeightLe.nonneg_of_one`). A family whose members *vary with ι* escapes this, and that is what the twists exploit.

## 2. The skeleton (all in `New/Determinant/Twist/LongForms.lean`)

`integral_forms_long` takes y₁…y_n independent, with n ≥ (1 − 4/b²)D, index at most δ and covolume at most c. It
concludes D·(mainAmount − 3E) ≤ c + 2δ. The proof has five steps.

1. **Complete to a basis.** `exists_span_isAuxiliaryForm_eq_top` completes the family with n′ ≤ 4D/b² auxiliary
   forms. These are projections of short spanning forms on Y₀. Each costs 2x₁²b² + b, and `mul_completion_cost_le`
   shows the total is at most D·b. This is why B has to fill all but a share 4/b² of the space.
2. **The product formula on one number.** `TwistedLattice.covolume_add_index_nonneg` writes, for each ι,

       Gram(1) = γ^{2n′} Gram(ξ_ι) · γ^{−2n′} · Z(1)/Z(ξ_ι),

   where Gram is the Gram determinant of the lifts of the completed basis. It then adds heights:
   - The index bounds Gram(ξ_ι) at ι, because the twist ξ_ι has conductor prime to ℓ.
   - The auxiliary scalar γ costs n′·b.
   - The ratio Z(1)/Z(ξ_ι) costs b_volume.
   - The covolume bounds every conjugate of Gram(1).

   Gram(1) ≠ 0 by injectivity of the lift. The product formula then gives
   0 ≤ c + 2δ + n′(…) + b_volume. **Everything nontrivial is in b_volume.**
3. **From the chain to single lifts.** `exists_chainDeterminant_one_div_eq` shows that Z(1)/Z(ϑ) equals the product
   over j of Z_j(1)/Z_j(ϑ^j), times the D-th power of (Nm Q)^{e/2} times ratios of Hecke L-values (`quotientRatio`).
   The uncomputed constants of the chain cancel in the ratio. This step is the exchange identity applied m² times in
   `New/Determinant/Exchange`, `Chain` and `AuxiliaryForms`.
4. **One lift.** `heightLe_liftDeterminant_ratio` (`New/OneLift/LiftVolumeHeight.lean`) shows that
   Z_j(1)/Z_j(ξ_ι^j) has height at most D·k·(log b · budget − directionAmount).
5. **Add up.** `heightLe_chainDeterminant_one_div` sums over the m lifts. Since m·k·directionAmount = mainAmount,
   b_volume = D(b + E − mainAmount). Substituting gives Theorem C.

So **Theorem C reduces to the claim: for one lift, the untwisted Gram determinant is smaller than the twisted one by
exp(D·k·directionAmount), in height.**

## 3. One lift: a comparison operator and Hecke L-values

Inside `heightLe_liftDeterminant_ratio`:

- **The comparison operator.** U_ϑ is a gluing map times its adjoint (`IsComparisonOperator`). It satisfies
  `exists_normDet_sq_mul_det_eq`: Z_j(ϑ) · det(pr U_ϑ) = C · (heckeValueProd(ϑ)/heckeValueProd(1))^D, with
  C ≠ 0 independent of ϑ. This is outline (8.27).
- **The two determinants.**
  - det(pr U_1) is bounded at every conjugate by exp(3D·f m b log² b). The image of U_1 z is orthogonal to the false
    lifts, so projecting it does not increase its length.
  - det(pr U_ϑ) is bounded at ι by the **denominator bound** β_ℓ, which comes from the regular family of twists. The
    β_ℓ add up over ℓ to at most `denominatorBudget`.
- **What is left: the Hecke L-value ratio.** `heightLe_inv_heckeValueProd_div` (`OneLift/HeckeValues/
  TwistedValueHeights.lean`) splits the inverse ratio into two kinds of pair:
  - **main pairs** (ν, z), k/2 of them, squared to give k, each of height at most 6·budget − directionAmount;
  - **ramified pairs**, 5m of them, each of height at most x₁. These are controlled by the choice of twist.

## 4. The heart: one main pair (`heightLe_inv_ratio`)

The inverse ratio |L(z, ν⁻¹)| / |L(z, (νϑ)⁻¹)| equals, up to a power of N(Q), ‖φ₁‖²/‖φ_ϑ‖². Here φ₁ and φ_ϑ are
the untwisted and twisted theta lifts of a Hecke character ν of U(1) to a definite U(2z). Using test forms Ξ, Ξ′ at ι
and at its conjugate, the proof writes the ratio as four factors and adds their heights.

| factor | height bound | source | meaning |
|---|---|---|---|
| ‖φ₁‖² (untwisted, a constant family) | budget − **Σ_τ jetSize(κ_τ)** | `heightLe_norm_trivialLift_sq` (`AlgebraicPartSize.lean`), from an exact formula `exists_log_norm_map_norm_sq_trivialLift_eq_add_sum_jetSize`, compared with an empty-row pair whose algebraic part is integral, so the unknown constant cancels | the untwisted norm is **at least** as large as the Gaussian-norm charge, at every conjugate: the Γ-factor and period power of an L-value of weight κ |
| ⟨pr Ξ, pr Ξ′⟩ | budget | the denominator bound (congruences with false lifts) | few congruences |
| 1/ρ² (a ramified ratio) | small | the regular family | |
| ρ²/(⟨Ξ, φ_ϑ⟩⟨φ_ϑ, Ξ′⟩) | 2·budget + **Σ_τ primeSum(κ_τ)** | `exists_isTestForm_le_norm_inner_trivialLift`: some integral test form, orthogonal to the false lifts, pairs with the twisted lift with valuation at most the local prime sum S_ℓ | the twisted lift is **at most** as divisible as the guaranteed prime sum |

The sum is 6·budget − Σ(jetSize − primeSum) = 6·budget − directionAmount.

**This is where "a nonzero integer is at least 1" really lives.** Two estimates, both *sharp*, about explicit
CM objects:

- **(i)** An exact archimedean evaluation: the squared norm of a lift of a Hecke character is an L-value with known
  Γ-factors, normalized by the Chowla–Selberg period.
- **(ii)** An *upper* bound for p-adic divisibility. The `Sharpness` folder ("the bound is attained") feeds it. It is
  the multivariable version of "v_p(A_n) = ⌊np/(p²−1)⌋ in 99.6% of cases", made exact up to errors by choosing the
  right test form and twist.

## 5. Why a twist at each prime

**The problem.** The untwisted L-values can carry *sporadic* extra divisibility, like irregular primes. For example,
the split prime 157 divides A_a exactly for a ≡ 101 (mod 156), and 8101 | A₂₀₀₁ (outline, Remark 6.5). Extra
divisibility of the untwisted object at ℓ would ruin a lower bound read at ℓ.

**The fix.** The proof never needs one object that is good at every prime:

- The product formula is applied to **one fixed number**, Gram(1).
- At each ι it is compared with a twisted family ξ_ι of conductor prime to ℓ. There the index hypothesis controls the
  denominators, and the divisibility is the guaranteed one, up to the congruence-number (Selmer) budget.
- "No single twist has to work at every prime" (outline §8). The twists are chosen in `New/Congruences/FitTwistsExist`.
- Regular means:
  - ratios of ramified L-values of height at most x₁;
  - congruence numbers whose logarithms add over ℓ to at most `denominatorBudget` = f a log³b/(m k).
- Bounding those congruence numbers is where the deep inputs enter (outline §14(5)):
  - Galois representations of unitary-group forms, built through Shimura varieties and p-adic Hodge theory in a
    weaker "most Frobenii" form;
  - Euler systems (Stickelberger and Kolyvagin) for the odd Selmer classes;
  - Taylor–Wiles auxiliary primes for the even ones;
  - the class number bound log h_E ≤ x³⁰.

## 6. What this says about where a weakness could hide

Logically, nothing is left open: `integral_forms_long` is a proved theorem. Mathematically, the load-bearing
claims are:

1. **Sharp divisibility upper bounds for twisted lifts.** These are uniform in many variables, at all ℓ at once, with a
   total congruence budget of f·a·log³b/(m·k) per lift and dimension. That is about 1/(mk) of the error unit. This is
   the most delicate quantitative input: Theorem A's slack m·rem is only meaningful because C's divisibility upper bound
   is this tight.
2. **The exact norm formula for lifts of Hecke characters.** Classical in kind (Rallis and Siegel–Weil), here for
   U(1) → U(2z).
3. **The exchange identities.** They move the twist from the chain to single lifts with explicit L-value factors.

For our project's thread, Theorem C is the dual of everything we tested. Our experiments were all lower bounds for
divisibility and upper bounds for size: Theorem A's side. The C side would be tested by the converse:

- **Size:** check that CM theta and L-value norms are not smaller than jetSize.
- **Divisibility:** check that twisted CM L-values are not more divisible than the ramp sum, at each prime, *for a
  well-chosen twist*.

A concrete one-variable version is a check for the lemniscate field Q(i): Hurwitz-type numbers twisted by a small
finite-order anticyclotomic character.

1. Do the sporadic split-prime divisors of A_a (157, 8101, …) disappear under a twist of conductor prime to them?
2. Does the inert valuation stay at exactly ⌊ap/(p²−1)⌋?

That is the "twist per prime" mechanism in its smallest form.
