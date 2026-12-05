# TWC-3 results: checking the derivation

The predictions are in `docs/twc3-prereg.md` (commit 331084b), written before any code. The code is in
`poc/stepanov/twc3.py` and `twc3.gp`. The logs are `twc3_v1.log` and `twc3_v2.log`, and the data are `twc3_V1.json` and
`twc3_V2.json`.

**Disclosure.** A smoke run at p = 13 and 17 came before the full run. It showed the same output as the full run. It
was used only to fix GP plumbing: parenthesization, the t_FFELT type, and closure calls. No constant or sign was
changed.

## V1: the Hasse identity. PASS, 76/76

For every prime 5 ≤ p ≤ 400, D^p X = Y·2c_p in F_p[X, Y]/(Y² − X³ + X). Here c_p is the coefficient of X^{p−1} in
(X³ − X)^{(p−1)/2}, and c_p = 0 exactly when p ≡ 3 (mod 4).

So, mod p:

- the jets are periodic in n with period p − 1 when p is split;
- they vanish after one period when p is inert.

## V2: explicit reciprocity with exact constants

**Setup checks**, at each p ∈ {13, 17, 29, 37, 41, 53, 61}:

- The kernel polynomial of 𝔭 was built numerically. It was recognized as having coefficients in (1/p)Z[i], with
  relative error at most 1e−90.
- It divides the p-division polynomial exactly.
- |Gal(N/K)| = (p − 1)/2.
- The values λ(σ) = σ(ϖ)/ϖ mod 𝔔 are exactly the squares in F_p^×.

| id | result |
|---|---|
| V2a: no digits below ϖ^{k/2} | **PASS**, every case |
| V2b/V2c: the leading digit ℓ_k·k! equals B_{k−2}/2 (twists) or −F_k U_{k−2}/2 (U), mod p | **PASS, 432/432 rows**. 205 of these have a nonzero residue, so the exact constant is tested and not just whether it vanishes. |
| V2d: ℓ_k ≡ 0 exactly at TWC-1's bad classes | **FAIL as written**, in 2 of 28 (object, p) cases |

**The V2d failures.** U at (37, k = 20) and (53, k = 20) has ℓ_k ≡ 0, but the jet U_{18} is not divisible by p. In both
cases F_20 ≡ 0 mod p, where F_k = 8(49 − 7^k) − 48(9 − 3^k) is the Euler-type factor from the auxiliary primes 3 and 7
used to build R_U.

This is consistent with V2c, which includes F_k, so it confirms the derivation. But the prereg's V2d sentence forgot
that factor. The correct statement is "ℓ_k ≡ 0 ⟺ p | F_k·U_{k−2}". With that wording every case agrees. The twists have
no such factor, and for them V2d holds in all 21 cases.

**The sporadic classes come out of the elliptic units:**

| p | object | class k |
|---|---|---|
| 37 | T3 | 28 |
| 41 | T11 | 32 |
| 53 | T3 | 44 |
| 53 | T7 | 36 and 40 |
| 53 | T11 | 40 |
| 61 | U | 36 and 56 |
| 61 | T11 | 32 |

In every case the leading digit of the ω^k-eigencomponent of log(elliptic unit) at 𝔔 vanishes exactly where the jet
does. Elsewhere it equals the jet times the predicted constant.

## Conclusion

The derivation in `docs/twc3-derivation.md` is confirmed in its exact form, up to the V2d wording slip:

1. Step 1, the Hasse invariant, explains the periodicity.
2. Step 2, first-layer Coates–Wiles reciprocity, explains each sporadic prime: a jet is divisible by p in class k
   exactly when the ω^k-part of an explicit elliptic unit is a local p-th power. The constant is k!/2 up to sign,
   with no fitting.
3. Step 3, index = class number, was already seen in TWC-2.

**Still open.** The 109 coincidence (U and T7 sharing classes 62 and 98) is still unexplained. 109 is beyond the V2
range, and the derivation only restates it as a joint vanishing of two specific units.
