# TWC-6: literature check, and the lemniscatic-trig identities behind U's zeros

This is exploratory and post hoc. Follows `docs/twc5-results.md`.

## 1. Literature (web search, 2026-12-05)

Nothing found describes the mirror pairing k + k′ ≡ (p + 3)/2 (mod p − 1). The nearest work:

- **Kummer- and Clausen–von Staudt-type congruences for Hurwitz numbers** (survey: Lozano-Robledo, RACSAM 2007).
- **Yager**, Compositio 1982: the Coates–Wiles irregularity criterion for Q(i), the curve y² = 4x³ − 4x.
- **Onishi's congruences**, as cited by Goto, arXiv:2204.04425. They relate Ш of quartic twists over Q(i) to
  Hurwitz-type numbers at primes ℓ ≡ 5 (mod 8), built from the Taylor coefficients of **sl and 1/sl**. Goto proves the
  Eisenstein (cubic) analogue.
- **Dainobu–Hirakawa–Matsumura**, arXiv:2205.08946: class numbers of Q(E[pⁿ]). This excludes y² = x³ − x.

No tables of irregular pairs for the lemniscatic case were found. The Onishi lead (sl, 1/sl, p ≡ 5 mod 8) prompted the
checks below.

## 2. Two exact identities, derived by hand and verified for all k at all 58 split primes 13 ≤ p < 700

Here ℘ = 1/sl², for the lattice ϖZ[i], with T = (0, 0) the (1 + i)-torsion point.

**(a) sl² = 1/℘ = −℘(z + T).** Use the distribution relation for the endomorphism 1 + i:

    ℘(z) + ℘(z + T) = (1 + i)²·℘((1 + i)z) + const.

Comparing jets at z = 0 gives

    (d/dz)^{k−2} sl² |₀ = (1 − (1 + i)^k) · U_{k−2}.

**(b) 1/sl = (1 + i)⁻¹[ζ(w) − ζ(w − T)] + const**, with w = z/(1 + i). This is the partial-fraction form of 1/sl on its
lattice (1 + i)ϖZ[i], the lemniscatic analogue of cot as a sum of simple fractions. Its derivative is a difference of
℘ at 0 and at T, and (a) then gives

    (k−1)! · [z^{k−1}] (1/sl) = (1 − 2(1 + i)^{−k}) · U_{k−2}.

**Consequences.**

- Every bad class of U is also a zero of the 1/sl and sl² coefficients.
- The extra zeros are exactly the zeros of the Euler-type factors at the prime 1 + i:
  - (1 + i)^k ≡ 1 mod 𝔭 for sl². This explains the arithmetic progressions of sl² zeros (step 36 at 109, 44 at 397).
  - (1 + i)^k ≡ 2 mod 𝔭 for 1/sl.
- **By hand:** for k ≡ 0 (mod 4), (1 + i)^k ≡ 2 means 2^{k/2−1}·(−1)^{k/4} ≡ 1. That needs the order of 2 to divide
  2(k/2 − 1), which has 2-adic valuation 1. When p ≡ 5 (mod 8), 2 is a non-residue, so 4 divides its order, and that
  is impossible.
- **Hence for p ≡ 5 (mod 8), U's bad classes are exactly the vanishing Taylor coefficients of 1/sl.** Scan, p < 4000:
  59 of 59, with no extras. For p ≡ 1 (mod 8), 1/sl has 115 zeros against U's 29, the extras being (1 + i)^k ≡ 2.

So the mirror is equally a property of the lemniscatic cosecant 1/sl. That ties it to the trig side, and to Onishi's
objects.

## 3. The mirror itself: still not derived

- No exact proportionality F_d ≡ λ·(factorial normalization)·G_{C−d} exists between any two of sl, 1/sl, sl² and ℘,
  for any C, at p = 109 or 397 (`twc6_mirror_search.py`).
- A search for zero-set coincidences among these four series, under index maps d ± d′ ≡ δ + {0, (p−1)/4, (p−1)/2,
  3(p−1)/4}, turned up only the identities of §2, the mirror itself, and a few 8-hit patterns that tie U pairs to the
  (1 + i)-order progression at 109 and 397. Those are too few to call (`twc6_zero_rel.py`).

**The candidate explanation is now sharper.** Under explicit reciprocity, the mirror says the ω^k- and
ω^{(p+3)/2−k}-components of the elliptic unit tend to be p-th powers together. The two characters differ by
ω²·(·/p), the Legendre symbol on (O/𝔭)^×. Two ingredients look relevant:

- the relevant Spiegelung involves the cyclotomic character κ₁κ₂ on K(E[p]);
- Onishi's congruences use the quartic residue symbol at ℓ ≡ 5 (mod 8).

So the next test is whether the mirror pairs are exactly the primes and classes where an Onishi-type quantity — a
quartic elliptic Gauss sum, or Ш of a quartic twist — is divisible by p.
