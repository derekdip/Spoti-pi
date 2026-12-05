# LEG-3: a proof of the odd-power Legendre bound for the lemniscate numbers

## Statement

Let p ≡ 3 mod 4 be prime and q = p². Let A_n = n!·[z^n] sl(z), the lemniscate (Hurwitz) numbers. Then for all
n ≥ 1,

  v_p(A_n) ≥ Σ_{h odd} ⌊n/p^h⌋.

The proof uses one cited input, (∗) below: a congruence of Honda / Atkin-Swinnerton-Dyer type for the curve
y² = x³ − x. Everything else is proved here. Each step is checked numerically in `poc/stepanov/leg3.py`
(`leg3.log`; predictions in `docs/leg3-prereg.md`).

## Reformulation

Put λ(n) = Σ_{e≥1} ⌊n/q^e⌋ = Σ_{h even, h≥2} ⌊n/p^h⌋. Legendre gives v_p(n!) = Σ_{h≥1} ⌊n/p^h⌋, so

  Σ_{h odd} ⌊n/p^h⌋ = v_p(n!) − λ(n).

The claim is therefore v_p(c_n) ≥ −λ(n) for the Taylor coefficients c_n = A_n/n! of sl.

Let H_q be the set of power series Σ c_n z^n with coefficients in Z_(p) ⊗ Q and v_p(c_n) ≥ −λ(n) for all n
(λ(0) = 0). **The claim is sl ∈ H_q.**

Two facts about λ are used:

- **(λ1) Superadditivity.** λ(a) + λ(b) ≤ λ(a + b), since ⌊a/Q⌋ + ⌊b/Q⌋ ≤ ⌊(a + b)/Q⌋.
- **(λ2) Digit formula.** (q − 1)λ(m) = m − s_q(m), where s_q is the base-q digit sum. This is Legendre's
  formula in base q. In particular (q − 1)λ(m) ≤ m − 1 for m ≥ 1. Also λ(qm) = m + λ(m).

## Lemma 1. H_q is a ring, and it contains Z_(p)[[z]].

The coefficient of z^n in a product is Σ a_i b_{n−i}, with valuation ≥ −λ(i) − λ(n − i) ≥ −λ(n) by (λ1).
Integral series trivially lie in H_q.

## Lemma 2. If E ∈ zH_q (no constant term), then E^{q^e} ∈ p^e H_q for every e ≥ 0.

*The case e = 1.*

- Write E = Σ_{m≥1} g_m z^m. The coefficient of z^n in E^q is a sum over multisets: exponents m_1, …, m_r with
  multiplicities k_1, …, k_r, Σ k_i = q and Σ k_i m_i = n. Each term is (q!/Π k_i!)·Π g_{m_i}^{k_i}.
- **If r = 1:** then k_1 = q and n = qm. The term has valuation ≥ −qλ(m). By (λ2),
  −qλ(m) = −λ(m) − (q − 1)λ(m) ≥ −λ(m) − m + 1 = 1 − λ(qm) = 1 − λ(n).
- **If r ≥ 2:** every k_i < q, so the multinomial coefficient is divisible by p. (Its valuation is
  (Σ s_p(k_i) − s_p(q))/(p − 1) = (Σ s_p(k_i) − 1)/(p − 1). This is a positive integer because at least two k_i
  are nonzero.) By (λ1), Σ k_i λ(m_i) ≤ λ(n), so the term has valuation ≥ 1 − λ(n).
- Hence E^q ∈ pH_q.

*Induction on e.* Let F = E^{q^{e−1}} ∈ p^{e−1}H_q, and write F = p^{e−1}F' with F' ∈ zH_q. The case e = 1
applied to F' gives F^q = p^{(e−1)q}F'^q ∈ p^{(e−1)q+1}H_q ⊂ p^e H_q. ∎

## Input (∗): the functional equation of arcsl (cited)

arcsl(X) = ∫_0^X dt/√(1 − t⁴) = Σ_{k≥0} u_k X^{4k+1}/(4k + 1), with u_k = binom(2k, k)/4^k.

> (∗) The series R(X) := arcsl(X) + (1/p)·arcsl(X^q) has p-integral coefficients.

- arcsl is the logarithm of the formal group of the curve y² = x³ − x (in the lemniscatic normalisation). At
  p ≡ 3 mod 4 this curve is supersingular, with a_p = 0.
- Honda's theory says the logarithm of the formal group of an elliptic curve over Z_p satisfies
  f(X) − (a_p/p) f(X^p) + (1/p) f(X^{p²}) ∈ Z_p[[X]]. This is the formal-group form of the Atkin-Swinnerton-Dyer
  congruences.
- With a_p = 0 this is (∗). References: T. Honda, "Formal groups and zeta-functions", Osaka J. Math. 5 (1968);
  M. Hazewinkel, *Formal Groups and Applications* (1978), the functional-equation lemma. Congruences of exactly this
  kind for CM curves are treated by Coster and van Hamme (1991). These references are given from memory and have not
  been checked against the texts.
- **Checked:**
  - C1: (∗) holds for every n ≤ 40001 at p = 3, 7, 11, 19, 23.
  - C2: the opposite sign, arcsl(X) − arcsl(X^q)/p, fails first at n = q at every one of these primes. So the
    sign matters, as the "alternating" L− in B4-1 indicated for the untwisted curve.
- **Partial elementary proof.** If p ∤ n, (∗) is immediate. If p ∥ n, the base-p carry when doubling k shows
  p | u_k. For n = q n', splitting the factors divisible by p out of binom(2k, k) gives u_k = p·U·u_{k'} with U a
  p-adic unit (C4 confirms v_p(U) = 0 in every case), and (∗) becomes the congruence
  v_p(U + 1) ≥ 1 + v_p(n') − v_p(u_{k'}). This is a Dwork/Morita-Γ_p-type congruence that we did not prove. In
  the data it holds with one unit to spare (minimum slack 1 in C4).

## The main argument

Write s = sl(z) = Σ g_n z^n, so that arcsl(s) = z.

1. **Iterate (∗).** arcsl(X) = R(X) − (1/p)·arcsl(X^q). Iterating, as a formal identity (the e-th term has order
   ≥ q^e):
   arcsl(X) = Σ_{e≥0} (−1/p)^e R(X^{q^e}).
2. **Substitute X = s.** R(X) = X + Σ_{j≥2} R_j X^j with R_j ∈ Z_(p) (the linear term is 1, since q ≥ 2). So
   z = Σ_{e≥0} (−1/p)^e R(s^{q^e}), which rearranges to

     s = z − Σ_{j≥2} R_j s^j − Σ_{e≥1} (−1/p)^e Σ_{j≥1} R_j (s^j)^{q^e}.      (†)

3. **Induction on n.** The claim is v_p(g_n) ≥ −λ(n). For n = 1, g_1 = 1. For n ≥ 2, the coefficient of z^n on
   the right of (†) involves only g_m with m < n, because each term is a product of at least two factors of s.
   Replace s by its truncation s_{<n}, which lies in zH_q by the induction hypothesis. Then:
   - s_{<n}^j ∈ zH_q, by Lemma 1;
   - R_j·(s_{<n}^j)^{q^e} ∈ p^e H_q, by Lemma 2, so (−1/p)^e times it lies in H_q;
   - every term of (†) lies in H_q, so v_p(g_n) ≥ −λ(n). ∎

**Corollary.** v_p(A_n) = v_p(n!) + v_p(g_n) ≥ v_p(n!) − λ(n) = Σ_{h odd} ⌊n/p^h⌋.

## Remarks

- **Generality.** The argument uses nothing about sl except (∗). The same proof gives: if f(X) = X + … has
  rational coefficients and f(X) ± (1/p) f(X^q) is p-integral, then the inverse series f^{−1} lies in zH_q. That
  is, the inverse series of a height-two logarithm of Honda type has coefficient valuations at least
  −Σ_{e≥1} ⌊n/q^e⌋. This is the exact, integer form of the "a·p/(p² − 1) gain" of the Alpöge-Claude argument
  (inert-prime divisibility, Rubinstein §I.4). The height-one analogue, with q replaced by p, is the statement
  that the Artin-Hasse-type inverse of Σ X^{p^e}/p^e has coefficient valuations ≥ −v_p(n!)-like bounds, and its
  sharpest case is e^z − 1 itself.
- **Sharpness.** LEG-2 found equality in 688 of 1005 cases, so the bound cannot be improved in general. The excess
  is irregular (LEG-2, D4).
- **Novelty.** The statement is very probably known to specialists in formal groups. We have not found it stated
  in this form, and it is recorded here as a proof modulo the cited (∗), with every step checked numerically. It
  is not a new theorem until checked against the literature.

## Checks (`leg3.log`)

| id | outcome |
|---|---|
| C1 | **pass.** (∗) with + sign: no non-integral coefficient for n ≤ 40001 at p = 3, 7, 11, 19, 23 |
| C2 | **pass.** The − sign fails first at n = q (9, 49, 121, 361, 529), then at 5q, 9q, … |
| C3 | **pass.** Lemma 2: 0 failures in 450 random trials (p = 3, 7; e = 1, 2; a third of them extreme, with v(g_m) = −λ(m)) |
| C4 | **pass.** v_p(U) = 0 in all 1445 cases; slack minimum 1 (≥ 0 required) |

## Correction (added after writing; found on re-reading Rubinstein §III.12)

- **(∗) is proved there.** (∗) is Theorem Le13, (III.406). Its proof is elementary, and it is used with Lemma Le14
  (a special case of Hazewinkel's functional-equation lemma, proved in full there). So (∗) needs no outside
  citation.
- **A stronger bound is proved there.** The bound proved above is implied by Theorem Le18,
  v_p(A_n) ≥ ⌊n p/(p² − 1)⌋, which is proved from Proposition Le15 (n!·g_n/p^{pj} is an integer for the inverse
  of L±) and Corollary Le16 (sl = U_p ∘ g_−, with U_p integral).
- **What the argument above adds.** Only a different route: the ring H_q and Lemma 2, in place of the change of
  scale r = p^{p/(q−1)} used in Le15. It does not give anything the explainer lacks.
- **Status.** LEG-2 and LEG-3 are a reproduction of §III.12, reached independently and in a weaker form. The
  explainer itself claims no novelty for this part, and attributes the phenomenon to Lubin-Tate, Honda, Deuring,
  Hurwitz and Katz.
