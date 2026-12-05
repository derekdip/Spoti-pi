# TWC-10 preregistration: a Stickelberger-class law for order-12 zeros, tested on fresh primes

Written before any computation with p > 16 000. Background: `docs/twc9-structure.md` §6.

## The law (derived post hoc in TWC-9, tested here on new primes)

For an order-12 position j, let j′ be its Galois partner (j′ ≡ j mod 4, j′ ≡ −j mod 3) and **s(j) = (j + j′)/24**.
The exact fits so far give |S_j S_j′| = 2^k · p^{s} · c, with c an odd integer:
- {7, 11}: s = 3/4
- {9}: s = 3/4
- {1, 5}: s = 1/4
- {3}: s = 1/4

Heuristic: the total size is about p^{3/4}, so the cofactor is c ≈ p^{3/4 − s}, and the zero rate is about 1/c.
- s = 3/4 ({7, 11}, {9}): bounded c, **flat positive zero rate**
- s = 1/2 ({2, 10}, {4, 8}, {6}): c ≈ p^{1/4}, **small rate, slowly decaying**
- s = 1/4 ({1, 5}, {3}): c ≈ p^{1/2}, **essentially never zero**

## Baseline (p < 16 000, already seen; `twc7_order12.json`)

| series | s = 3/4 | s = 1/2 | s = 1/4 |
|---|---|---|---|
| cl | 0.188 / 0.182 | 0.029 / 0.028 | 0.014 / 0.003 |
| sl | 0.105 / 0.107 | — | 0 / 0 |
| 1/sl | 0.203 / 0.207 | — | 0 / 0 |

Each cell gives the rate for p < 8000, then for 8000 ≤ p < 16 000. sl and 1/sl have no s = 1/2 positions.

## Fresh test: all p ≡ 1 (mod 12) with 16 000 < p < 32 000. Series coefficients are exact mod p.

| id | prediction | pass if |
|---|---|---|
| R1 | the s = 3/4 rate is flat and positive in each series | rate ≥ 0.08 **and** within ±0.08 of the p < 16 000 rate, for cl, sl and 1/sl |
| R2 | s = 1/4 almost never vanishes | rate ≤ 0.01 in each series |
| R3 | cl s = 1/2 is intermediate | 0.005 ≤ rate ≤ 0.05 |
| R4 | strict ordering in cl | rate(3/4) > rate(1/2) > rate(1/4) |
| R5 | the cofactor stays bounded for sl {7, 11} | sample 15 primes ≡ 5 mod 16 in 16 000–20 000. Every nonzero case fits 2^k·p^{3/4}·c exactly (error < 1e−10), with c odd and ≤ 25 |

Not predicted: whether s = 1/2 decays measurably. It is reported descriptively, rate against p.
