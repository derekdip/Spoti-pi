# TWC-20 pre-registration: 2-adic resolvent probe for a_λ

Written before any computation of periods.

## Reduction to a cyclic quartic field
Setting: ℓ ≡ 1 mod 8 and λ primary. Ψ_t = cl((1−i)ϖt/λ) for t ∈ (Z/ℓ)* (Ônishi–Sairaiji's ψ). Ψ is even and
χ_λ(−1) = 1.

**Periods.** For k = 0, 1, 2, 3, define
  T_k = Σ_{1≤t≤(ℓ−1)/2, χ_λ(t) = i^k} Ψ_t.

Then egs = R := T₀ + iT₁ − T₂ − iT₃.

**Where everything lives.**
- The T_k lie in the cyclic quartic extension M/K cut out by χ_λ, inside the λ-ray class field. M is
  unramified at (1+i).
- R is the Lagrange resolvent of T₀ for M/K.
- From Ônishi–Sairaiji (egs = A·λ̃³, λ̃ a 2-unit) and our table:
  - v_{1+i}(R) = 2·v₂(a_λ) + [cell is a √2 cell].
  - The Asai class is exactly the √2 cells (1, χ=1) and (9, χ=i), where the conjecture says v_{1+i}(R) ≥ 5.
  - The other √2 cells should have v = 3.
  - The ζ₈ cells should have v = 2.
- Since i ≡ 1 mod (1+i): **R ≡ Tr_{M/K}(T₀) = T₀ + T₁ + T₂ + T₃ mod (1+i)**, and more generally the low-order
  2-adic digits of R are fixed by the reduction of the T_k at primes over (1+i).

Data: P_λ(X) = Π_k (X − T_k), computed numerically and rounded to Z[i][X].

## G1 (confirmatory; must pass for G2 to be read)
For every ℓ ≡ 1 mod 8 with ℓ < 3000, all of the following hold:
- (a) **Integrality.** The coefficients of P_λ round to Z[i] with error < 10⁻⁶.
- (b) **Ground truth.** v_{1+i}(R) from the exact a_λ matches the cell rule above.
- (c) **Frobenius.** The factorization of P_λ mod (1+i) over F₂ has all factors of degree d, where d is the
  multiplicative order of χ_λ(1+i) ∈ μ₄ (Frobenius at (1+i) in M ↔ χ(1+i)).
  - If (c) fails uniformly but holds with χ̄, or with a fixed ± twist, record that as a convention, not a failure.
  - Exception: if P mod (1+i) is inseparable (repeated factors), that alone falsifies "T₀ generates M with
    good reduction". Record it.

## G2 (exploratory, decides GO)
Search for a rule on ℓ < 1000 and validate it on 1000 < ℓ < 3000. The rule must decide in-class vs
out-of-class, i.e. v_{1+i}(R) ≥ 5 vs ≤ 3. It may use only:
- (i) ℓ mod 16;
- (ii) Frobenius / splitting data of P_λ at (1+i);
- (iii) the valuations v_{1+i} of Tr(T₀), of T₀ − T₂ and T₁ − T₃ (via their norms to K), and of
  disc(P_λ);
- (iv) P_λ mod (1+i)^k for k ≤ 4.

**GO** iff a rule using (ii)–(iv) is found that has **zero errors on the validation range** and is *not*
just a restatement of "χ(1+i) and ℓ mod 16" (that restatement is the definition of the class, and it
explains nothing). In other words, the class must be visible as a **cancellation mechanism inside R**,
such as v(T₀ − T₂) = v(T₁ − T₃) with leading terms cancelling exactly in class.

**NO-GO** iff no such rule is found. In that case, write up and move to the paper draft.

**Prior:** 35% GO.
