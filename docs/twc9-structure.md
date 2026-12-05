# TWC-9 (exploratory, not preregistered): the algebraic structure of the order-12 central values

Question: why does L(1, ψχ_j) vanish at about 20–30% of primes for j = 7, 11, but never for j = 1, 5? TWC-8 showed that
neither root-number parity nor a self-dual × square decomposition forces these zeros. Everything below is
post hoc. Code: `poc/stepanov/twc9_*.py`.

## Objects

Elliptic Gauss sums: S_j(λ) = Σ_{ν ∈ (O/λ)*} χ_j(ν)⁻¹ · sl(2ϖν/λ), with the canonical χ_j (TWC-8).
- sl(iz) = i·sl(z) kills every ineligible j identically.
- At eligible j, S_j = 0 exactly where the sl series vanishes mod p: 181, 853, 997 (`twc9_egs.log`).

## Findings

1. **Nonzero S are Gauss-sum-like.**
   - S¹² ∈ Z[ζ₁₂], recovered exactly at 110–150 digits (`twc9_pow.py`).
   - At 13, 37, 61 its norm involves only 2 and p: |S_j|·|S_{5j}| = 2^a · p^{b/4} exactly.
2. **The pure-quartic positions are Asai's invariant.**
   - S⁴ ∈ Z[i], with S = A_λ × (2,p-part), where A_λ is an odd integer.
   - Observed values: 1 at most primes, 5 at 229, 15 at 709, 11 at 373.
   - This is Asai/Ônishi's A_λ, and explains O1 (always odd, so central nonvanishing).
3. **Order-12 = cubic Gauss sum × β.**
   - R = S_j / S_q, with q the pure-quartic index, transforms by a cubic character, so R³ ∈ Q(ζ₁₂) (`twc9_ratio.py`).
   - In every case the ideal factors as (R³) = 𝔮^{3k} · (𝔭𝔭′²)^{±1} · A^{−3} · (β)³:
     - 𝔮 is the prime above 2, with k ∈ {1, 3, 4, 5};
     - (𝔭𝔭′²)^{±1} is exactly the Stickelberger factorization of a cubed cubic Gauss sum;
     - the leftover is always a perfect cube (β)³.
   - So, up to units: **S_j = (2-power) · g(ρ)^{±1} · A_λ · β_λ**, where g(ρ) is a classical cubic Gauss sum.
4. **The two orbits differ in β** (`twc9_beta.py`, all eligible p ≡ 1 mod 12, p < 900):

| orbit | β observed |
|---|---|
| {7, 11} (p ≡ 5 mod 16) | unit at 37, 229, 373, 421, 613, 661, 709, 757; **0** at 181, 853. Nothing else |
| {1, 5} (p ≡ 13 mod 16) | unit at 13, 61, 109, 541, 733, 829; norm 13² at 157, 23² at 349, 11² at 397 and 877. **Never 0** |

   So the vanishing is concentrated in a single new invariant β_λ ∈ Z[ζ₁₂]:
   - for {7, 11} it is **two-valued** (0 or a unit);
   - for {1, 5} it is small but never 0, the analogue of "A_λ is odd".
   - Bounded size is what makes a non-decaying zero rate possible. And since N(β) ≪ p, "p divides β" forces β = 0,
     which is why "p ∣ coefficient" is the same as "L = 0".
5. **Not a simple cubic residue condition.**
   - Tested S_7 = 0 ⇔ Σ c_k·ind(x_k) ≡ 0 (mod 3), with x_k ∈ {1+i, a, b, 3, 2±i}, over 243 cases (p < 8000).
   - The best accuracy was 0.70–0.75, below the 0.79–0.85 baseline. Rejected (`twc9_cubic.py`).

## 6. The mechanism: the Stickelberger exponent saturates the size (p < 12 000)

`twc9_betasize.py` works in double precision; the logs are `twc9_betasize*.log`. For every eligible prime,
Y = |S_j|·|S_{5j}| / p^{b/4} is **exactly 2^k × (odd integer c)**, with fit error at most about 1e−16.

| orbit (sl) | p-power b/4 | cofactor c |
|---|---|---|
| {7, 11}, p ≡ 5 (mod 16) | 3/4 | **bounded**: below 6000, c = 1 (29 primes), 3 (9), 11, 13, and **0** at 7 primes. From 6000 to 12 037, c = 1 (25), 3 (8), 9 (2), 11 (2), 13 (1), and 0 at 9. Zero rate 15% then 19%: flat |
| {1, 5}, p ≡ 13 (mod 16) | 1/4 | **grows**: median 3 → 31 → 61 over p < 1500, 1500–3000, 3000–6000; log c ≈ 0.76·log p. Never 0 |

Reading:
- **Same total size.** Both orbits have |S_j S_{5j}| ≈ 2^k·p^{3/4}·O(1).
- **{7, 11}: the budget is used up.** The cubic Gauss sum enters with exponent +1, and Stickelberger divisibility
  already accounts for p^{3/4}. What's left is an odd integer of bounded size, and such an integer is 0 at a fixed
  positive rate.
- **{1, 5}: slack.** The Gauss sum enters with exponent −1, leaving about p^{1/2}. A cofactor that size is 0 with
  probability about p^{−1/2}.
- **In series language:** the coefficient at a high degree jm (7m, 11m) is p-adically very divisible for free. "p
  divides it" then forces the bounded integer c to be 0, which is the exact equivalence of TWC-8.
- **Consistent with Asai's own data** (arXiv:0707.3711, Appendices). His central quartic a_π (j = 9) is odd with
  |a_π| ≤ 49 up to p = 4·10⁶, i.e. intermediate slack of about p^{1/4}. His cubic zeros (p ≡ 1 mod 18) thin out
  slowly. He wrote of the cubic case: "any reason or any rule is not known yet".
- **Asai's 1+i rule reproduces in our data:** for j = 9 and the quadratic j = 6 (`twc9_asai.py`), zeros occur only when
  χ(1+i) takes the special value. For genuinely order-12 χ (j = 7, 11) no 1+i condition separates zeros from
  non-zeros.

**1/sl (U, including p = 109)** (`twc9_betasize_invsl.log`):
- {7, 11} at p ≡ 13 mod 16 vanishes at 13 of 36 primes, including 61, 109, 397, 541.
- Where the clean form fits (b = 3), c ∈ {1, 3, 5, 13}. At other primes a p^{7/4} form with medium c fits instead.
- This is consistent with the TWC-6 identity 1/sl = (Euler factor at 1+i) × U. The Euler factor carries odd primes
  that should be divided out first. That has not been done yet.

## Caveats

- The sums use sl, so they cover the sl series: {7, 11} at p ≡ 5 mod 16 and {1, 5} at 13 mod 16. The 1/sl = U case at
  p = 109 needs the analogous sum with 1/sl (or ζ). It is not done here.
- The β table is 20 primes. "Two-valued" is an observation, not a theorem.

## Next

- Get a closed form for β_7. By the cubic-period identity, S_7 = η₀ + ω̄η₁ + ωη₂, so β_7 measures how far the three
  periods are from equal. A bound |σ(β)| < 2 in all embeddings would prove "0 or unit".
- Find the congruence that keeps β_1 away from 0.
