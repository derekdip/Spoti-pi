# TWC-8 results: the Hecke character behind the sl / 1/sl / U order-12 zeros

Preregistration: `docs/twc8-prereg.md` (d995f2b), with the addendum C1 (c260f2f) written before the confirmation run.
Code is in `poc/stepanov/twc8_*.py`, logs `twc8*.log`.

## As preregistered (49 primes p ≡ 1 mod 12, p < 1300): mostly FAIL as written

| id | result |
|---|---|
| H0 (trivial η reproduces cl) | **FAIL as written**: 48/49, miss at 1153 |
| H1 (one η for sl) | **FAIL as written**: the trivial η was unvalidated at 11 primes, including the zero case 997 |
| H2 (one η for 1/sl) | **FAIL as written**: no η matches; 61 and 1021 match none |
| H3 (≥ 95% validated) | PASS, 98.05%. But all 84 failures sat on the 1/sl positions, so this number hid the problem |

## Two defects, diagnosed after seeing the output

1. **Missing Euler factor at 2.** At d = jm ≡ 3 (mod 4), χ_j(i) = i⁻¹, so α·χ_j(α) is unit-invariant and the
   character is unramified at (1+i). The code zeroed every a_n with n even. That is why no conductor fit.
   - With the factor restored, all 84 validate at conductor 4p (checkfeq ≈ −50).
   - `twc8_fix.py`.
2. **Generator labelling.** An arbitrary primitive root can turn χ_j into χ_{7j}. Even j are unaffected; odd j move
   7 → 1 and 11 → 5.
   - The misses (61, 997, 1021, 1153) were exactly the primes with g^{(p−1)/4} ≢ i (mod λ).
   - Canonical choice: g^{(p−1)/4} ≡ i, where i ↦ r = −a/b.

The 2-adic twists η explored in TWC-7 were artefacts of defect 1.

## Confirmation C1 (fresh primes 1300 < p < 2300): PASS

- **66/66** series × prime cases agree; 11 are nonempty; no triple unvalidated (`twc8_confirm.log`).
- Statement: for F ∈ {cl, sl, 1/sl} and eligible j, **p ∣ coef_F(j(p−1)/12) ⇔ L(1, ψχ_j) = 0**.
- Here ψ is the Hecke character of y² = x³ − x, **with no 2-adic twist**, and χ_j is the canonically normalized
  order-12 character mod λ.
- At p = 109 (1/sl = U): L(1, ψχ_7) = L(1, ψχ_11) = 0, at conductor 4·109, with feq ≈ −52.

## Are the zeros forced? (exploratory)

**Root number: no** (`twc8_rootnum.py`, 539 validated L-functions, p < 1300).
- No ψχ_j is self-dual: the a_n are non-real, and the dual is ψ̄χ_{−j}, with conductor at λ̄.
- At all 43 zeros the root number is a generic complex unit, never ±1.
- In the self-dual Galois-orbit package {ψχ_j, ψχ_{5j}, ψ̄χ_{7j}, ψ̄χ_{11j}}, the sign is
  |ε_j|²·|ε_{5j}|² = +1 identically.

**Self-dual × square: no for sl and 1/sl** (`twc8_square.py`).
- The central character's p-part is ω^{jm}; this was checked numerically to 1e−10.
- φ = (conjugate self-dual)·μ² needs ω^{jm} to be a square, i.e. jm even.
- At j = 7, 11, cl positions all have m even (90 zeros / 428 positions); sl and 1/sl positions all have m odd, where
  the decomposition is impossible.
- Yet sl has 38/246 zeros and 1/sl has 72/228, including 109 (m = 9).

**The zeros are still not generic.**
- At j = 7, 11 the rate is flat, about 20–30%, from p ≈ 100 to 16000 in every series.
- p < 1300: j = 7 and j = 11 each vanish at 14/49 primes. j = 1 and j = 5 never vanish (0/49 each). Every other j
  vanishes at 1–4/49.
- j = 7, 11 are where the quartic part of χ_j is conjugate to the i ↦ ψ(i) direction.
- The mechanism is **open**. It is neither parity nor a square-twist reduction.

## Status of "why 109"

U and 1/sl vanish mod 109 at degrees 63 and 99 because L(1, ψχ_7) = L(1, ψχ_11) = 0. The second zero is the Galois
conjugate of the first, so they come as a pair. This is confirmed on fresh primes. Why the central values at j = 7, 11
vanish so often is unexplained.
