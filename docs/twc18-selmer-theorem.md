# TWC-18 — the (1+i)-Selmer group of the quartic twists equals the Asai class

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

## Proof and status
Steps 1, 3 and 6 are proofs from classical inputs. Steps 2 and 5 are certified finite computations. Step 4
is classical. Step 3's per-class rule (which D-classes contain i) is covered by the certified table and
not stated in closed form.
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
6. **Identification of D — PROVED** (see "Proof of step 6" below). D_j = s·λ^k with s = (−1)^{(p−1)/4}, for
   (j, k) = (9, 1) and (3, 3). It uses only Ireland–Rosen's formula and quartic reciprocity.

## Proof of step 6
**Conventions.**
- λ is primary (λ ≡ 1 mod 2+2i), and p = Nλ ≡ 1 mod 12.
- g is a primitive root mod p with g^{(p−1)/4} ≡ r, where r ≡ i mod λ (`twc8_confirm.canon`). Then
  χ_j(α) = ζ₁₂^{j·ind_g α}.
- ψ(π) = π for primary π, where π is a primary prime above a rational prime q ≡ 1 mod 4.

**Lemma A (χ₃ is the quartic residue symbol).** If α ≡ g^m mod λ, then α^{(p−1)/4} ≡ r^m ≡ i^m mod λ.
So χ₃(α) = i^{ind α} = (α/λ)₄, and χ₉(α) = i^{3·ind α} = conj (α/λ)₄. This holds by the choice of g; there
is nothing to check.

**Lemma B (Ireland–Rosen, *A Classical Introduction to Modern Number Theory*, ch. 18 §4).** For primary
π ∤ 2D with Nπ = q, #E_D(F_q) = q + 1 − 2·Re( conj[(D/π)₄]·π ). So the Grössencharacter of E_D/K is
ψ_D(π) = conj[(D/π)₄]·π. Checked in our conventions: 292/292 random (D, π) (`twc18_step6.py`).

**Lemma C (quartic reciprocity and the supplement for −1).** For distinct primary primes λ, π, with
Nλ = p and Nπ = q:
- (λ/π)₄ = (π/λ)₄·(−1)^{((p−1)/4)((q−1)/4)};
- (−1/π)₄ = (−1)^{(q−1)/4}.

See Ireland–Rosen ch. 9 or Lemmermeyer, *Reciprocity Laws*, ch. 6. Checked: 2464/2464.

**Proposition.** Let s = (−1)^{(p−1)/4}. Then ψ_{sλ} = ψχ₉ and ψ_{sλ³} = ψχ₃ as Hecke characters.

*Proof.* Let π be primary, π ∤ 2p, Nπ = q, and let k be odd. Lemma C gives

  (sλ^k/π)₄ = (s/π)₄·(λ/π)₄^k = (π/λ)₄^k·(−1)^{((q−1)/4)·([s = −1] + k(p−1)/4)}.

The choice s = (−1)^{(p−1)/4} makes [s = −1] ≡ (p−1)/4 mod 2. Since k is odd, the exponent is even, so
(sλ^k/π)₄ = (π/λ)₄^k. Conjugating:
- k = 1: conj (π/λ)₄ = χ₉(π) by Lemma A;
- k = 3: conj (π/λ)₄³ = (π/λ)₄ = χ₃(π).

By Lemma B, ψ_{sλ^k}(π) = ψχ_j(π) for every degree-1 prime π outside a finite set. The ratio of the two
Hecke characters is then a finite-order character that is trivial on a set of primes of density 1, so it
is trivial. ∎

- **The other sign gives a different character.** It multiplies by (−1)^{(q−1)/4}, which is non-trivial.
  So s is forced, matching the trace-matching data (1110/1110) and the direct identity check (4928/4928).
- **Consequence.** L(s, ψχ_j) is the L-function of E_{D_j}/K, and the Selmer computation of steps 1–5
  applies to exactly the right curve.

## What this does and does not give
- **Unconditional.**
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
