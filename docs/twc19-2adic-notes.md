# TWC-19 (exploratory) — the 2-adic structure of a_λ, and where a proof would come from

Code: `poc/stepanov/twc19_explore.py`. Normalization: Ônishi–Sairaiji's a_λ, confirmed in
`docs/twc18-prior-art.md`.

## 1. Only v₂ is informative at this size
- |A_λ| is tiny: Ônishi–Sairaiji hope |A_λ| < ℓ^{1/4}, about 12 for ℓ < 20 000. So a_λ/2^v is almost always
  1 or 3, and residues of the odd part mod 8 reflect size, not arithmetic.
- Example: in the Asai class, all 29 non-zero j = 9 cases have odd part ≡ ±1 mod 8. That is an artifact of
  a_λ/4 ∈ {±1, ±2}.
- Counting over (p mod 32, χ(1+i)), (λ mod 2^M, χ(1+i)) and similar cells shows no determinism beyond
  small-cell effects.

## 2. The valuation law is the 2-part of BSD, given the Selmer theorem
Under BSD, (a_λ/2)² = #Ш(E_λ/K) (Ônishi–Sairaiji, Remark 5.6). Using our Selmer theorem (TWC-18):
- **Outside the class:** Ш[1+i] = 0, so Ш[2^∞] = 0 and a_λ/2 is odd. **v₂(a_λ) = 1**, as observed in
  401/401 cases.
- **Inside the class with egs ≠ 0:**
  - Coates–Wiles gives rank 0, so the extra Selmer class lives in Ш, and Ш[1+i] ≅ Z/2.
  - So Ш[(1+i)^∞] ≅ Z[i]/(1+i)ⁿ is cyclic. Its order 2ⁿ is a square, so n is even and n ≥ 2.
  - Hence v₂(a_λ/2) = n/2 ≥ 1, i.e. **v₂(a_λ) ≥ 2**, as observed in 95/95 cases.
  - The values seen, v₂ ∈ {2, …, 6}, correspond to Ш of order 4, …, 4⁵.

So the conjecture "2 ∥ a_λ outside the class, 4 | a_λ inside" is equivalent (given our proved Selmer
theorem) to the 2-part of BSD for these curves in analytic rank 0. It refines Asai's observation
a_λ ∈ 2Z, for which no proof is known.

## 3. Literature on 2-adic valuations of CM L-values over Q(i)
- **Zhao** (Math. Proc. Camb. Phil. Soc. 1997, 2001, 2003) gives "lowest 2-power" criteria and lower bounds
  for y² = x³ − D²x, by induction on the number of prime factors.
- **Nomoto** ([arXiv 2207.10380](https://arxiv.org/abs/2207.10380)) treats general D ∈ Z[i], which covers
  our quartic twists.
  - Bound: v₂(L₂(ψ̄_{−D}, 1)/Ω) ≥ (r(D) − 2)/2. **This is vacuous for a single prime (r = 1).**
  - His Prop. 2.1 gives the 2-adic Euler-factor correction, depending on (i/D)₄.
- Also: Coates–Kim–Liang–Zhao (Münster J. Math. 2014); Coates–Li–Tian–Zhai (Proc. LMS 2015);
  Qiu–Zhang (2002); Choi (2019).
- **So, for a single Gaussian prime, no exact or non-trivial 2-adic result appears to be known.** That is
  consistent with Ônishi–Sairaiji's "no proof is known".

## 4. A route to a proof (proposal, not done)
- The values ψ(r/λ) = cl((1−i)ϖr/λ) are Galois conjugates of Λ = ψ(1/λ) in the ray class field
  L = K(λ-division), which is unramified over K at 2.
- So egs = Σ_{r∈S∪iS} χ_λ(r)·σ_r(Λ) is a **Lagrange resolvent** of Λ for the quartic character χ_λ.
- Because L/K is unramified at 2, O_L ⊗ Z₂ is locally free over the group ring. The 2-adic valuation of
  the resolvent is therefore the valuation of the χ-coordinate of Λ in a normal integral basis at 2.
  - In particular, v₂(egs) can be read off from **Λ modulo small powers of 2** in the residue rings of L
    at the primes above 2.
  - Those reductions are governed by λ-torsion of a model of y² = x³ − x with good reduction over a
    small extension of Q₂(i).
- Plan:
  1. Compute Λ and its conjugates exactly modulo 2^k, for example via the minimal polynomial of Λ over
     K, or via reduction of torsion.
  2. Show that the χ-coordinate vanishes mod 2 (Asai's evenness), and identify exactly when it vanishes
     mod 4. The target is the Asai class.
- This is the analytic mirror of the 2-adic Lagrangian computation in TWC-18, and plausibly where the two
  meet.
