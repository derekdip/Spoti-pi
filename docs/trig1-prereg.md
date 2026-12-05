# TRIG-1: trig (circle, genus 0) against lemniscate (elliptic, genus 1). Predictions (before the code runs)

Each trig object is paired with its lemniscate counterpart:

- **Parametrization:** sin against sl. Both are inverse functions of ∫ dt/√(1 − t^k), with k = 2 and k = 4.
- **Weierstrass function:** 1/sin² against 1/sl² = ℘ for y² = 4x³ − 4x.
- **Normalisation:** "E_n" := n·(n − 2)!·[z^{n−2}](f − 1/z²)/2^n. This gives ±B_n (Bernoulli) for f = 1/sin², and the
  Hurwitz numbers for f = 1/sl².

The primes 3 and 7 are inert in Q(i), and 5 is split.

| id | check | prediction |
|---|---|---|
| T1 | v_3(n![z^n] sin) = 0 for all n, while v_3(A_n), with A_n = n![z^n] sl, is between 0.85 and 1.05 times the height-two rate 3n/8 for n ≡ 1 mod 4 in [301, 401] | pass |
| T2 | the same at p = 7: v_7(A_n) is between 0.75 and 1.05 times 7n/48, and sin gives 0 | pass |
| T3 | control at the split prime 5: v_5(A_n) for n in [301, 401] is at most 0.1·n (no height-two gain) | lean pass |
| T4 | denominators, n ≤ 200. For sin: 3 divides the denominator of B_n for every even n ≥ 2, and 7 divides it exactly when 6 \| n (von Staudt-Clausen). For sl: for every n ≡ 0 mod 4, neither 3 nor 7 divides the denominator of E_n, and the odd part of the denominator is the product of the primes p ≡ 1 mod 4 with (p − 1) \| n (Hurwitz's analogue) | pass |

What it would mean: the trig parametrization has no divisibility at all, and its Weierstrass analogue has every
small prime in its denominators. The lemniscate gains at the height-two rate at inert primes and keeps them out of
its denominators. That would be the concrete form of "trig substitution is height one; the argument needs height
two".
