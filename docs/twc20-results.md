# TWC-20 results: 2-adic resolvent probe. Verdict: NO-GO

Pre-registration: `docs/twc20-prereg.md` (43acfaf).

Code:
- `poc/stepanov/twc20_periods.py` (float64); output in `twc20_rows.json`.
- `twc20_mp_check.py` (40-digit recheck).

Sample: all 46 primes ℓ ≡ 1 mod 8 with ℓ < 3000.

## G1 (confirmatory)

**(a) Integrality: fails as written on the numerical threshold; holds in substance.**
- 45/46 primes have rounding error < 10⁻⁶.
- ℓ = 2377 had error 1.7·10⁻⁶ in float64. Rechecking at 40 digits gives error 1.3·10⁻³¹, with the same
  Z[i] coefficients.
- So P_λ ∈ Z[i][X] for all 46.

**(b) Ground truth: pass.** v_{1+i}(R⁴) = 4·(2v₂(a_λ) + [√2 cell]) in 46/46.

**Labeling bug, fixed.** The script first marked the class as cells (1,0) and (9,1) of its ind1i
exponent. That is the χ̄ convention. The exact valuations put the class at (1,0) and (9,3):
- v(R) ≥ 5 there, in 10/10 cases;
- v(R) ≤ 3 everywhere else, in 36/36 cases.

This is the same Asai class as TWC-18, written in the other convention. All of G2 below uses the
corrected label.

**(c) Frobenius: fails as written.**
- P_λ ≡ (X + c)⁴ mod (1+i) for all 46 primes: the four periods are congruent modulo every prime of M
  above 2.
- So the Frobenius/factorization test is uninformative.
- The pre-registration's gloss ("inseparable falsifies good reduction") was a reasoning error.
  - When (1+i) splits, the residue fields are F₂, so Z[i][T₀] can never be 2-maximal.
  - Inseparability only says the period order is non-maximal at 2. M is still unramified there.

## G2 (decides GO): NO-GO

**(iii) Galois-invariant valuations.** These are v(Tr T₀), v(N(T₀−T₂)·N(T₁−T₃)), v(N(T₀−T₁)) and
v(disc P).
- For ℓ ≡ 1 mod 16 they separate the class: v(Tr) ≥ 5 in class (4/4), versus 2 or 4 outside (18/18).
- For ℓ ≡ 9 mod 16, in-class (9,3) and out-of-class (9,1) are identical in every invariant:
  v(Tr) = 2, v₀₂ = 4, v₀₁ = 4.
- So no rule exists here.

**(iv) P_λ mod (1+i)⁴, i.e. mod 4.**
- Residue classes mix in-class and out-of-class primes, for both ℓ ≡ 1 and ℓ ≡ 9.
- Mod 8 (beyond the allowed k ≤ 4) almost every prime is its own class: 32 classes for 46 primes. That
  is memorization, not a rule.

## Reading
- For ℓ ≡ 9 mod 16 the whole distinction sits in R = (T₀−T₂) + i(T₁−T₃).
  - Outside the class it cancels to v = 3; inside, to v ≥ 5.
  - Nothing symmetric in the periods sees this, nor do the low 2-adic digits of their polynomial.
- The resolvent formulation moves the problem rather than simplifying it. Proving the law this way needs
  the 2-adic expansion of the periods at a fixed prime above 2. That is essentially the original question.
- Post-hoc, untested: for ℓ ≡ 1 mod 16, "v(Tr T₀) ≥ 5 in class" is a clean pattern. But it
  is downstream of the definition (χ(1+i) = 1), not a mechanism.

**Decision per pre-registration:** stop this route and move to the paper draft of the Selmer theorem.
