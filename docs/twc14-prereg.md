# TWC-14 pre-registration — the BSD picture: do the pieces fit together?

Committed **before** any of the tests below are run.
Disclosure: c values for the non-{7,11} classes were computed in TWC-9 §6 at small p.
Their prime factorizations were never examined for the structure tested here.

## The idea
Fix p and λ. Let L_λ/K be the cyclic degree-12 extension of K = Q(i) with conductor λ. Its characters are
the χ_j. Each Galois orbit of ψχ_j cuts out an abelian variety B over K, a factor of Res_{L_λ/K} E:

- **Pair classes** {1,5}, {2,10}, {4,8}, {7,11}: the coefficient field is Q(ζ12), so B is an abelian
  surface over K with CM by Q(ζ12), and L(B/K,1) = |L_j L_j′|² ∝ c².
- **Self-paired classes** {3}, {6}, {9}: the coefficient field is Q(i), so B is an elliptic curve over K.
  It is the quadratic twist (j = 6) or a quartic twist (j = 3, 9) of E. Here L(B/K,1) = |L_j|² ∝ c.

BSD in rank 0 gives L(B/K,1)/Ω = |Ш|·∏Tam/|tors|². The Cassels–Tate pairing is compatible with the
Rosati involution, which is complex conjugation on the coefficient field. So |Ш| = N(𝔞) for a
conjugation-stable ideal 𝔞, with Ш ≅ M ⊕ M as modules. Tamagawa numbers at λ for these twists contribute
only 2s, plus 3s for the surfaces, which pick up cubic ramification. Hence:

## Predictions
- **P1 (pair classes, all series).** Every prime q ≡ 5 or 7 mod 12 divides c to an even power.
  This is the norm law from Q(√3), the fixed field of conjugation on Q(ζ12).
  - Tested on classes {1,5}, {2,10}, {4,8}, {7,11} for sl, 1/sl and cl wherever eligible.
  - **Pass:** zero violations.
- **P2 (self-paired classes).** The odd number c is a **perfect square**.
  - Tested on classes {3}, {6}, {9}, all eligible series.
  - **Pass:** zero violations. I also report the weaker "square up to a factor 3".
- **P3 (rank, j = 6).** B = E^μ: y² = x³ − μ²x over K. Here μ ∈ {λ, iλ} is chosen *without labels*,
  as the one whose quadratic residue symbol (μ/α)_2 matches χ_6(α) on small primary primes α.
  - Search for non-torsion points in K using 2-covers (full 2-torsion over K), for p < 20 000.
  - **P3a:** no point at any p where cl{6} is non-zero. This is a theorem (Coates–Wiles/Rubin);
    a violation means a bug.
  - **P3b:** points are found at ≥ 30% of the cl{6} zero primes. This is a guess at search sensitivity.
  - **P3c (control):** for the other μ, found points do not track the cl{6} zeros.

## Method notes
- c is computed in double precision with the TWC-11 code, for all p ≡ 1 mod 12 below 100 000:
  - |S_j S_j′| / p^s = 2^{k/2} · c, with c odd, allowing half-integer 2-exponents;
  - a fit is accepted if its relative error is < 1e-7; otherwise it is reported as unfit.
- The power of the test is reported: how many c values contain a prime that could violate it.
