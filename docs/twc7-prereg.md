# TWC-7: the Ônishi test. Predictions (before the code runs)

**Source.** Ônishi–Sairaiji, arXiv:2108.09013, read through an extraction of the HTML; Asai is cited there.

**Notation.**

- sl(u) = Σ C_n uⁿ and cl(u) = sl(u + ϖ/2) = Σ D_n uⁿ.
- G_n = n!·D_n.
- d = ¾(p − 1).
- λ = a primary prime (λ ≡ 1 mod (2 + 2i)), with N(λ) = p.

**The cited results:**

| result | case | statement |
|---|---|---|
| Asai + Ônishi Thm 4.1 | p ≡ 13 mod 16 | egs(λ) = A_λ·λ̃³, with A_λ **odd**, and A_λ ≡ −¼·C_d mod p as the minimal residue |
| Ônishi Thm 7.1 | p ≡ 1 mod 8 | egs(λ) = 0 ⇔ p ∣ G_d, where egs(λ) = Σ_{ν ∈ S∪iS} χ_λ(ν)·cl((1 − i)ϖν/λ) and χ_λ is the quartic residue symbol |

About 18% of Asai's 172 examples with p ≡ 1 mod 8 have egs = 0.

**Link to the mirror (exact arithmetic, not a test).** The mirror is k ↔ (3p + 1)/2 − k on the classes k = degree + 1
of 1/sl, or equivalently of U. Its fixed class (3p + 1)/4 is degree ¾(p − 1) = d, which is Ônishi's index. In degree
terms the mirror is deg ↔ 3(p − 1)/2 − deg.

## Tests

The code is `poc/stepanov/twc7_onishi.py`.

| id | prediction |
|---|---|
| O1, normalization check | For every p ≡ 13 mod 16 with p < 16000, the minimal residue of −¼·C_d mod p is odd and nonzero |
| O2, reproducing Thm 7.1 | For p ≡ 1 mod 8 with p < 1500, compute egs(λ) numerically (40 digits). Predict p ∣ G_d ⇔ \|egs\| < 10⁻²⁰ for every prime, and a vanishing share between 8% and 35% |
| O3, the mirror in sl | For p ≡ 5 mod 8 with p < 16000, the zeros of C_n mod p (n ≡ 1 mod 4, n < p) pair under n + n′ = 3(p − 1)/2 at ≥ 5 × the random-placement null, with ≥ 3 pairs |
| O4 (uncertain), the mirror in cl | For p ≡ 1 mod 8 with p < 16000, the off-centre zeros of D_n mod p (n even, (p − 1)/2 < n < p) pair under n + n′ = 3(p − 1)/2 at ≥ 3 × null |
| O5, no central vanishing for p ≡ 5 mod 8 | sl at d (p ≡ 13 mod 16) and 1/sl at d (p ≡ 5 mod 16, equivalently U at class (3p + 1)/4) are never ≡ 0 mod p, for p < 16000. The sl half follows from O1 (Asai). The 1/sl half is a new prediction by analogy |
| O6 (exploratory, no prediction) | For p ≡ 1 mod 8, are primes with egs = 0 (central vanishing, a true L-value zero) more or less likely to carry off-centre cl mirror pairs? |
