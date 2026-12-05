# LEG-3: a proof of the LEG-2 lower bound. Predictions for its checks (before the code runs)

## The argument (written out in `docs/leg3-proof.md`)

**Notation.**

- p ≡ 3 mod 4, q = p², and λ(n) = Σ_{e≥1} ⌊n/q^e⌋.
- H_q is the set of series Σ c_n z^n over Z_(p) with v_p(c_n) ≥ −λ(n).

**Claim.** sl ∈ zH_q. Since v_p(n!) − λ(n) = Σ_{h odd} ⌊n/p^h⌋, this is the LEG-2 bound.

**Proof plan.**

1. **Lemma 1.** H_q is a ring. This follows because λ is superadditive.
2. **Lemma 2.** For E ∈ zH_q, E^{q^e} ∈ p^e H_q. Multinomial coefficients do the work, together with
   (q − 1)λ(m) = m − s_q(m), where s_q is the base-q digit sum.
3. **Input (∗).** arcsl(X) + (1/p)·arcsl(X^q) has p-integral coefficients. This is Honda's functional equation for
   the formal group of y² = x³ − x at a supersingular prime (a_p = 0), equivalently an Atkin-Swinnerton-Dyer
   congruence. It is cited, not proved here.
4. **Induction.** Iterating (∗) gives z = Σ_e (−1/p)^e R(sl^{q^e}) with R integral. Lemma 2 then bounds the
   coefficient of z^n by induction on n.

## Checks

| id | check | prediction |
|---|---|---|
| C1 | (∗) with the + sign: for p = 3, 7, 11, 19, 23 and every n = 4k + 1 ≤ 40001, the coefficient of X^n in arcsl(X) + arcsl(X^q)/p is p-integral | pass |
| C2 | the − sign version, arcsl(X) − arcsl(X^q)/p, is not integral; it fails first at n = q | pass |
| C3 | Lemma 2 on 300 random series E ∈ zH_q (p = 3, 7; degree ≤ 200, e = 1, 2; including extreme cases with v(g_m) = −λ(m) exactly) | pass |
| C4 | the factorisation u_k = p·U·u_{k'} for n = 4k + 1 = q(4k' + 1), with U a p-adic unit and u_k = binom(2k, k)/4^k: v_p(U) = 0 for all such n ≤ 40001, and we report v_p(U + 1) − 1 − v_p(n') + v_p(u_{k'}) ≥ 0. This is the form (∗) takes, and the elementary first step toward proving it | pass, by (∗) |
