# TWC-18 — prior-art check, and the resulting framing

## What is already known
- **Asai (2007)**, *Elliptic Gauss sums and Hecke L-values at s=1*
  ([arXiv 0707.3711](https://arxiv.org/abs/0707.3711); RIMS Kôkyûroku Bessatsu B4, 79–121).
  - L(1) is expressed through elliptic Gauss sums.
  - Non-vanishing outside the quartic class.
  - The observation that a_λ is even, with no proof.
- **Ônishi–Sairaiji (2021)** ([arXiv 2108.09013](https://arxiv.org/abs/2108.09013)).
  - **Same curves.** E_λ: y² = x³ − λx for ℓ ≡ 1 mod 8, and E_{−λ} for ℓ ≡ 13 mod 16. So our step 6 (the
    identification of D) is **known**.
  - egs(λ) = A_λ·λ̃³, where A_λ = (√2 or ζ₈, times a unit)·a_λ, indexed by (ℓ mod 16, χ_λ(1+i))
    (table 5.5).
  - "it is observed by Asai that a_λ is in 2Z, but any proof of this is not known yet."
  - Conditionally on full BSD, (a_λ/2)² = #Ш (Remark 5.6). If egs = 0, the MW-rank is 2 (Remark 6.5).
  - Vanishing of egs is equivalent to certain Kummer-type congruences (Theorem 7.1).
  - **No descent or Selmer computation.**
- **Kling–Savoie (2024/25)** ([arXiv 2410.22714](https://arxiv.org/abs/2410.22714)); see also Savoie
  ([arXiv 2506.17605](https://arxiv.org/abs/2506.17605)).
  - General φ-Selmer groups of y² = x³ + bx over Q(i).
  - **Closed-form local conditions at 1+i** (Prop. 3.6), together with invariants of primary elements
    satisfying [(1+i)/π]₄ = i^{m_π} (Lemma 2.4).
  - They do not state the single-prime case, and make no link to Asai or elliptic Gauss sums.
  - Our step 2 (the certified 2-adic table) is an independent, computer-certified version of what their
    Prop. 3.6 gives in closed form. Our Selmer theorem is very likely a **corollary of their framework**.

## What appears to be new (as far as this search found)
1. **Selmer class = Asai class** for j ∈ {3, 9}, with the extra Selmer class always i, and the
   interpretation of Asai's congruence class as the condition that the global class i lies in the local
   Lagrangian W₂(λ^k).
   - Technically, it is probably a short corollary of Kling–Savoie plus Ônishi–Sairaiji's identification.
     It should be presented that way.
2. **An unconditional corollary** (Selmer theorem + Coates–Wiles):
   - Outside the Asai class, rank E(K) = 0 and Ш[1+i] = 0.
   - Inside the class, if egs(λ) ≠ 0, then Ш(E/K)[1+i] ≅ Z/2. A non-trivial Ш is forced, without assuming
     BSD.
3. **The 2-adic valuation law for a_λ** (an observation; it refines Asai's unproven "a_λ ∈ 2Z").
   - Normalization: Y = 4|A_λ|², with |A_λ/a_λ|² from table 5.5. This gives a_λ ∈ Z in 496/496
     non-vanishing cases with p < 20 000.
   - **Outside the Asai class: v₂(a_λ) = 1 exactly** (401/401).
   - **Inside the class with egs ≠ 0: v₂(a_λ) ≥ 2** (95/95). For j = 9 the values are 2 or 3; for j = 3
     they range from 2 to 6.
   - **Normalization — CONFIRMED** (`poc/stepanov/twc18_norm.py`).
     - Analytically: Ônishi–Sairaiji's egs(λ) = Σ_{ν∈S∪iS} χ_λ(ν)·cl((1−i)ϖν/λ) runs over half the
       residues. Our cl-series runs over all of them with the same weight χ_λ = (·/λ)₄, and cl is even
       with χ_λ(−1) = 1. So S₉ = 2·egs. Together with λ̃⁴ = −λ this gives **Y = 4|A_λ|²**.
     - Numerically, from their definitions (S a 1/4-set, λ̃ = γ⁻¹∏_{r∈S} sl((1−i)ϖr/λ)), on 46 primes
       p ≡ 1 mod 8 below 3000:
       - S₉/egs = 2 to about 1e−13;
       - |γ⁴| = 1;
       - after fixing their stated root-of-unity ambiguity in λ̃, A_λ/(table factor) is a real integer
         a_λ with 4|factor|²·a_λ² = Y, in every case.
     - This also confirms the column order of table (5.5).
     - The statement about a_λ is in their normalization for E_λ (j = 9). For j = 3 (E_{λ³}, not treated
       by them) it uses the same normalization by analogy.
     - Caveat: the sign of a_λ is not determined, because of the ambiguity in λ̃. This is irrelevant for
       v₂.
   - **Consistency.** With Remark 5.6 under BSD, (a_λ/2)² = #Ш. So v₂(a_λ) = 1 ⇔ #Ш is odd ⇔ Ш[1+i] = 0,
     which is our Selmer theorem outside the class. Inside, a_λ/2 is even, matching the forced
     Ш[1+i] ≅ Z/2.

## Framing for a write-up
- Present the result as the **descent counterpart of Asai's theorem**, proved using Kling–Savoie's local
  conditions and Ônishi–Sairaiji's identification. Do not present it as a new Selmer computation.
- Headline: **Asai's class is the Selmer class.** As corollaries: forced Ш[1+i] when egs ≠ 0 in the class
  (unconditional), and a conjectural 2-adic law refining Asai's observation, with data.
- **Open target with real content:** prove 2 ∥ a_λ outside the class and 4 | a_λ inside it. This is an
  analytic (Gauss-sum) statement. Proving it would settle Asai's open observation and give the analytic
  mirror of the Selmer theorem. The likely tools are 2-adic congruences for elliptic Gauss sums, in the
  spirit of Ônishi–Sairaiji's Kummer congruences mod ℓ, but at 2.
