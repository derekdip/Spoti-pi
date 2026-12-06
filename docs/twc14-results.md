# TWC-14 results — the BSD picture

Pre-registration: `docs/twc14-prereg.md` (dbc5f90).
Code: `poc/stepanov/twc14_c.py`, `twc14_check.py`, `twc14_rank.py`, `twc14_euler2.py`.

## Summary
The zeros behave as **positive-rank events** of explicit abelian varieties B over K = Q(i).
B is cut out of E: y² = x³ − x over the cyclic degree-12 extension of K with conductor λ.
The cofactor c behaves like the Tate–Shafarevich group plus Tamagawa factors in the BSD formula.
All pre-registered predictions pass for sl and cl.
1/sl fails as written; a post-hoc Euler-factor correction fixes it and **survives a held-out test**.

## P1 — the Q(√3) norm law in the pair classes (p < 100 000)
| Series | Classes | Non-zero c | Informative | Violations |
|---|---|---|---|---|
| sl | {1,5}, {7,11} | 1138 | 51 | **0** |
| cl | {1,5}, {2,10}, {4,8}, {7,11} | 6873 | 260 | **0** |
| 1/sl, raw | {1,5}, {7,11} | 770 (+314 unfit) | — | 491 — **FAIL as written** |

"Informative" means c contains a prime q ≡ 5 or 7 mod 12, so it could have violated the law.

## P2 — perfect squares in the self-paired classes (p < 100 000)
| Series | Classes | Non-zero c | c > 1 | Non-squares |
|---|---|---|---|---|
| sl | {3}, {9} | 1193 | 515 | **0** |
| cl | {3}, {6}, {9} | 4525 | 1593 | **0** |
| 1/sl, raw | {3}, {9} | 1193 | 874 | 605 — **FAIL as written** (c = 5·□) |

## 1/sl: the Euler factor at 2 (post-hoc, then held out)
The 1/sl positions are exactly where ψχ_j is unramified at 2 (TWC-8). There the Gauss sum carries
the factor 1 − a_j/2, with a_j = (1+i)·ζ12^{j·ind(1+i)}. Its norms produce the stray 5s
(|2 − a|² = 10) and the √13s ((8−2√3)(8+2√3) = 52). The correction divides by |1 − a_j/2|·|1 − a_j′/2|.

- **Exploration set (p < 40 000):** 0 violations in all four classes, and 198/199 pair-class fits
  become integral.
- **Held out (40 000 < p < 100 000, 1341 primes, code unchanged):**
  - 0 violations and 0 unfit, across 1278 non-zero c values;
  - 261 non-trivial self-paired values, all squares.

Multiplying by the factor instead also removes the violations, so that check alone does not
discriminate. Only division gives integral, sl/cl-like c values, with no spurious 13s.

## P3 — points of infinite order, j = 6 (p < 20 000, 555 primes)
B = E^λ: y² = x³ − λ²x over Q(i). μ = λ was chosen without labels: its quadratic symbol matches
χ₆ on 100% of small primes, against about 41% for iλ. The search used 2-covers with box H = 20.
Points were verified on the curve and shown non-torsion in PARI.

| | Points found | At cl{6} zeros | At non-zeros |
|---|---|---|---|
| μ = λ | 11 | **11 / 23 (48%)** | **0** |
| μ = iλ (control) | 3 | 1 | 2 (73, 2689) |

- **P3a pass:** no points at non-zero primes. This direction is a theorem, so it also checks the code.
- **P3b pass:** 48% ≥ 30%.
- **P3c pass:** the control twist does not track the zeros.
- **Precision:** a point was found at 11 of the 23 zeros and at none of the 532 other primes. At the
  4% base rate, 11 hits out of 11 has probability about 10⁻¹⁵ by chance.
- **The 12 zeros without a point** (3361 … 17137) are presumably points too high for H = 20.

## Status
- **Supported:** zero ⇔ positive rank of B/K. The direction rank > 0 ⇒ L = 0 is a theorem; the
  converse is BSD. In rank 0, c² or c matches |Ш|·Tam, with Ш conjugation-stable.
- **Explained by this:** the norm law, the 3s (Tamagawa numbers from cubic ramification), the 1/sl
  anomalies, and why Tunnell-type searches failed (the twists here are not quadratic).
- **Not obtained:** a closed rule for which p give positive rank. That is as hard as rank
  prediction for twist families in general.
- **Literature:** not yet checked for whether this interpretation is already known.
