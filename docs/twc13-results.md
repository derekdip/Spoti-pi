# TWC-13 results — Tunnell-type screen over Q(√3)

Pre-registration: `docs/twc13-prereg.md` (32bfd9f). Code: `poc/stepanov/twc13_hilbert.py` and `twc13_screen.py`.
Log: `twc13_screen.log`. Summary: `twc13_summary.json`.

**Outcome: NULL, as predicted.** No rule from either family was exact on the training primes (p < 30 000)
for any target, so nothing reached the test stage.

| Target | Primes < 60k | Train zeros | Test zeros | Train-exact rules | Success |
|---|---|---|---|---|---|
| sl {7,11} | 386 | 24 | 17 | 0 | 0 |
| 1/sl {7,11} | 383 | 49 | 31 | 0 | 0 |
| cl {7,11} | 732 | 74 | 48 | 0 | 0 |
| cl {9} | 732 | 46 | 43 | 0 | 0 |
| cl {6} | 1501 | 31 | 15 | 0 | 0 |
| cl {2,10} | 1501 | 15 | 15 | 0 | 0 |
| cl {4,8} | 1501 | 11 | 8 | 0 | 0 |

Search size: 2800 features per prime (560 diagonal ternary forms over Z[√3] × 5 multipliers).
Rules tested: single vanishing, plus every feature pair f₁ = κ·f₂.
Counting code verified against brute force (12/12).

## Post-hoc diagnostic (not preregistered)
`twc13_nearmiss.py` looks for the single "r_Q(mν) = 0" predictor with the best MCC over all p < 60 000.

- Best MCC is only 0.08–0.16 for every target.
- The best features either flag one or two zeros, or fire on hundreds of non-zeros.
- So no single feature even approximately predicts the zeros.

Approximate pair rules were not scanned. The exact-match hashing used for pairs cannot measure near-misses.

## Reading
- Together with TWC-12, two Tunnell-shaped searches are now null:
  - diagonal ternary forms over Q at p, 3p, 4p, 12p;
  - diagonal ternary forms over Q(√3) at mν.
- This is consistent with the structural caveat in the prereg. Waldspurger/Tunnell criteria govern
  *quadratic* twists, and the χ_j here are order-12 characters. For higher-order twists no
  theta-coefficient criterion is known, even in the cubic-twist literature.
- Still untried: non-diagonal forms; forms over Z[i] or Q(ζ12); larger coefficient sets.
  I see no specific reason to expect those to succeed.

The investigation stands where TWC-12 left it. The mechanism is explained, and the exact vanishing rule
is open, as in Asai and Ônishi–Sairaiji.
