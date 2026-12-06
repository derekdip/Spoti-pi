# TWC-12 — Searching for an explicit formula for c (exploratory)

Status: **exploratory, not preregistered**. Recommended after TWC-11 as a final attempt
at a *rule* for when the elliptic Gauss sums vanish. The result is a clean null.

Background (TWC-9/11): |S_j S_j'| = 2^k · p^s · c, with c an odd integer and s set by the
class. A zero occurs exactly when c = 0. The question here is whether c, or just the
event c = 0, is given by some explicit arithmetic object, such as a theta series coefficient.

## Results

| Test | Script | Outcome |
|---|---|---|
| c is a norm from Z[√3] (primes ≡ ±5 mod 12 occur only to even powers) | twc11 data | **holds 1122/1122** (sl, p ≡ 5 mod 16, p < 200k) |
| \|S7/S11\| = ε^n · \|γ/γ'\| for a fundamental unit ε = 2+√3 | `twc12_gamma.py` | **fails**: the deviations are spread uniformly over 0–0.5 |
| The zero set is the same for λ and λ̄ | `twc12_conj.py` | **same 52/52** (p < 4000), so zeros depend only on p |
| Diagonal ternary theta screen | `twc12_theta.py` | **0 exact hits for all 7 targets** |

The c values up to 200k are 1, 3, 9, 11, 13, 23, 25, 27, 33, 37, 39, 49, 59, 61, 73 and 121.
Kanou's bound |a_π| ≤ 49 in the quartic case suggests the same kind of small values.

### Theta screen details

- **Forms:** 560 diagonal ternary forms with coefficients drawn from {1,2,3,4,6,8,9,12,16,18,24,32,36,48}.
- **Arguments:** representation numbers r_Q(m) at m ∈ {p, 3p, 4p, 12p}.
- **Candidate rules:** "zero ⇔ r_{Q1}(m) = κ·r_{Q2}(m)", with κ a ratio from {1,2,3,4,6,8}. This is the Tunnell-type shape.
- **Fitting:** trained on p < 50 000 and required to be exact on every training prime; tested on p < 200 000.

| Target | Primes | Zeros | Train-exact rules |
|---|---|---|---|
| sl {7,11} | 1122 | 89 | 0 |
| 1/sl {7,11} | 1138 | 177 | 0 |
| cl {7,11} | 2212 | 291 | 0 |
| cl {9} | 2212 | 227 | 0 |
| cl {6} | 4472 | 130 | 0 |
| cl {2,10} | 4472 | 61 | 0 |
| cl {4,8} | 4472 | 39 | 0 |

## Reading

- The Z[√3] norm structure is strong evidence that c = |N(γ)| for some algebraic γ.
  This fits the Galois pairing j ↔ j′, whose fixed field contains √3.
- The simple unit-ratio test fails, so γ is not related to the individual S_j in the obvious way.
- No Tunnell-type criterion exists *within this search space*. The following were not tried:
  - non-diagonal forms;
  - forms over Z[i] or Q(√3);
  - Hilbert modular forms of half-integral weight over Q(√3), which the norm structure points toward.
- This matches the literature: Asai says "any reason or any rule is not known yet" for the cubic case.

State of the investigation: the mechanism is explained (TWC-8–11). The zeros are L(1, ψχ_j) = 0
for non-self-dual Hecke L-functions, and they are not forced by root numbers. Their frequency is
ordered by the forced p-power s. The exact rule for c = 0 remains open.
