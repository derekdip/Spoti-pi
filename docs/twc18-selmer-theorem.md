# TWC-18 — the (1+i)-Selmer group of the quartic twists equals the Asai class: proof skeleton

Code: `poc/stepanov/twc18_local2.py` (exact 2-adic local images), `twc18_fix.py`, `twc18_check.py`,
`twc18_lagr.py`, `twc18_reduce.py`, `twc18_dform.py`, `twc18_finite.py`.
Data: `twc18_local2_table.json` (256 classes of D, certified).

## Theorem (target)
Let p ≡ 1 mod 4, let λ = a + bi be the primary prime above p (λ ≡ 1 mod 2+2i), and let E_D: y² = x³ − Dx
over K = Q(i).
- If p ≡ 5 mod 8, then Sel^{(1+i)}(E_{±λ^k}/K) = ⟨−D⟩ for k = 1, 3.
- If p ≡ 1 mod 8, then s := dim Sel^{(1+i)}(E_{λ^k}/K) − 1 ∈ {0, 1}, and **s = 1 iff**
  - (p ≡ 1 mod 16 and χ(1+i) = 1), or
  - (p ≡ 9 mod 16 and χ(1+i) = i).

  Here χ(1+i) = [(1+i)/λ]₄ for k = 3, and its conjugate for k = 1. The extra Selmer class is then i.

Combined with the identification D₉ = ±λ and D₃ = ±λ³ (step 6), this says: **the Selmer class of ψχ_j
is exactly Asai's class**, for j = 3, 9.

## Proof skeleton and status
1. **Local image at λ is {1, −D}.** λ is odd, so |E(K_λ)/(1+i)E(K_λ)| = |E[1+i](K_λ)| · c(E′)/c(E) = 2.
   T ↦ −D, which is non-trivial because v_λ(D) is odd. *Standard (a few lines).*
2. **Local image at (1+i).**
   - It depends only on D ∈ K_v*/K_v*⁴ (256 classes): D ↦ Dt⁴ is an isomorphism and x ↦ t²x keeps the
     square class.
   - Its size is |E[1+i]|·|1+i|_v⁻¹·1 = 4, since E_{−4D} = E_D.
   - For **all 256 classes**, 4 distinct classes were exhibited from explicit points. With the size
     formula, this certifies each image exactly. *Done (computer-certified).*
   - **Structure:** with the Hilbert symbol, K_v*/K_v*² ≅ F₂⁴ is a nondegenerate alternating space
     (−1 = i² is a square). Each image is a Lagrangian, as Tate duality predicts for a self-dual isogeny,
     and **all 15 Lagrangians occur**.
   - The image depends on D's unit part mod π⁷ (mod π⁵ when v(D) is odd).
3. **Reduction lemma.** Sel/⟨−D⟩ ≅ {d ∈ ⟨i, 1+i⟩ : d is a square mod λ, and d ∈ W₂(D)}.
   - Proof: multiply a Selmer element by −D if necessary to make it a λ-unit, then apply step 1.
     *Elementary.*
   - Checked against TWC-17: 1110/1110.
   - In every case, A(D) := ⟨i, 1+i⟩ ∩ W₂(D) is either trivial or {1, i}. Since i is a square mod λ exactly
     when p ≡ 1 mod 8, the p ≡ 5 mod 8 case follows. *This needs a clean statement of which D-classes
     contain i (the descent quartic for d = i: D + t⁴ ∈ i·K_v*² for some t).*
4. **Supplementary law.** [(1+i)/λ]₄ = i^{(a−b−b²−1)/4}. *Classical; matches the direct symbol 555/555.*
   - It depends on λ mod 16.
   - χ₃(1+i) = [(1+i)/λ]₄ and χ₉(1+i) is its conjugate, in the TWC convention (555/555).
5. **Finite check.** Over all primary λ mod 64 with p ≡ 1 mod 8, i ∈ W₂(λ^k) ⇔ the Asai condition, for
   k = 1 (j = 9) and k = 3 (j = 3). This covers 256 class-checks per j with **0 mismatches**. Both sides
   depend only on λ mod 16, so this is a complete verification. *Done (computer-certified).*
6. **Identification of D (still empirical).** D₉ = λ and D₃ = λ³ for p ≡ 1 mod 8; D₉ = −λ and D₃ = −λ³ for
   p ≡ 5 mod 8. This held for 1110/1110, found by trace matching. *To prove:*
   - the Hecke character of y² = x³ − Dx is ψ times a conjugate quartic residue symbol of D
     (Ireland–Rosen, ch. 18);
   - χ₃ = (·/λ)₄;
   - quartic reciprocity, whose sign factors should produce the ± depending on p mod 8.

## What this does and does not give
- **Unconditional (once step 6 is written out).**
  - Outside the Asai class, rank E(K) = 0 and Ш[1+i] = 0.
  - Inside it, Sel^{(1+i)} has exactly one extra dimension, spanned by i. So rank_{Z[i]} = 1, or
    Ш[1+i] ≅ Z/2, but not both.
- **Not implied: that L ≠ 0 outside the class.** Getting there from rank 0 needs a "converse theorem", and
  the available ones for CM curves (via Rubin's main conjecture) use odd primes split in K, not our 2-adic
  descent.
  - Asai proved that non-vanishing directly, by congruences. Our theorem is its **algebraic (descent)
    counterpart**, and the two agree, as BSD predicts.
- **The Asai class is a 2-adic Lagrangian condition.** Asai's congruence condition (p mod 16 and the
  quartic symbol of 1+i) is precisely the condition that the global class i lies in the local
  Lagrangian W₂(λ^k).

## Bug note
`twc16_selmer.cls2` assigns unit-class labels in order of first encounter, so the labels are not stable
across processes. TWC-16b and TWC-17 are unaffected: each computed within a single process and stored only
ranks. TWC-18 uses a canonical labelling (`canon2`).
