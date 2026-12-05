# TWC-7 results: the Ônishi test, and what the mirror really is

The predictions are in `docs/twc7-prereg.md` (commit cf19168). The code is `poc/stepanov/twc7_onishi.py`, with log
`twc7.log`. One smoke run at p < 400 preceded the full run; it changed nothing.

## Preregistered tests: all pass

| id | result |
|---|---|
| O1: Ônishi Thm 4.1 normalization, −¼·C_{¾(p−1)} minimal residue odd and nonzero (p ≡ 13 mod 16, p < 16000) | **PASS**, 232/232. The values are mostly ±1, as for Asai's A_λ |
| O2: egs(λ) = 0 ⇔ p ∣ G_{¾(p−1)} (p ≡ 1 mod 8, p < 1500, egs computed to 40 digits) | **PASS**, 55/55. Vanishing share 0.20, with \|egs\| ~ 10⁻³⁹ at the zeros |
| O3: sl mirror pairs about ¾(p−1) (p ≡ 5 mod 8) | **PASS**: 19 against a null of 0.094 |
| O4: cl mirror pairs (p ≡ 1 mod 8) | **PASS**: 45 against a null of 0.147. Central cl vanishing share 0.148 for p < 16000 |
| O5: no central vanishing for p ≡ 5 mod 8 (sl at 13 mod 16, 1/sl = U at 5 mod 16) | **PASS**, 466/466 |
| O6 (exploratory) | primes with central vanishing: 7 of 67 carry an off-centre cl pair. Others: 38 of 386. No association |

So the mirror is centred on Ônishi's index ¾(p − 1), and his central theorem reproduces exactly.

## What the mirror actually is (post hoc, found while reading the output)

**1. Every mirror pair sits at the same two degrees, 7(p − 1)/12 and 11(p − 1)/12.**

| series | pairs at these degrees |
|---|---|
| sl | 19/19 |
| cl | 45/45 |
| U / 1/sl | 36/38, p < 16000 |

The two U exceptions are both at p = 7669. So the "mirror" is not a reflection of all classes. It is a statement about
**order-12 positions** d = j·m, with m = (p − 1)/12: the quartic centre 9m, shifted by ±2m.

**2. At order-12 positions, zeros come in Galois-conjugate pairs, 100% of the time** (`twc7_order12.py`, p < 16000,
p ≡ 1 mod 12). Let j ↦ j′ be the map with j′ ≡ j (mod 4) and j′ ≡ −j (mod 3). This is ζ₃ ↦ ζ₃⁻¹ acting on an order-12
character. It pairs {1, 5}, {2, 10}, {4, 8} and {7, 11}, and fixes 3, 6 and 9. **Every** zero at a non-fixed j had its
partner zero too.

The zero rates are far above the 1/p expected by chance:

| series | positions | zero rate |
|---|---|---|
| 1/sl | 7, 11 | 36/114 |
| sl | 7, 11 | 19/123 |
| cl | 7, 11 | 45/214 |
| cl | 9 | 29/214 |
| cl | 6 | 22/451 |

Single zeros occur only at the fixed j.

**3. For cl, the zeros are exactly central zeros of Hecke L-functions** (`twc7_lfun.py`). Let ψ be the Hecke
character of y² = x³ − x, so ψ((α)) = α for α primary, and let χ_j be the order-12 character mod λ. Build
L(s, ψχ_j) from its Dirichlet series and let PARI solve for its complex root number.

At all 12 primes tested, the set {j : L(1, ψχ_j) = 0} **equals** the set of j with p ∣ cl-coefficient at degree j·m:
- pairs at 61 {2, 4, 8, 10}, 193 {7, 11}, 409 {7, 11}, 433 {2, 10} and 877 {4, 8};
- singles at 337 {6}, 577 {6} and 937 {3};
- 601 {7, 9, 11};
- none at 73, 97 or 157.

So **the pairing is forced.** L(ψχ_j) and L(ψχ_{j′}) are Galois conjugates: σ: ζ₃ ↦ ζ₃⁻¹ fixes ψ's values in Z[i].
One vanishes exactly when the other does. The high rate is the usual rate of central-zero vanishing driven by the
root number, the same phenomenon as Ônishi's 15–20% central vanishing.

The residue conditions fit this reading:
- cl zeros at 6 and 9 occur only when 2 is a quartic residue (22/22 and 29/29);
- cl zeros at {4, 8} occur only when −3 is a quartic residue (9/9).

**4. For sl and 1/sl (hence U), the same mechanism is indicated but not established.**
- With ψ alone, L(1, ψχ_j) has no zeros at the U / 1/sl pair primes.
- Twisting ψ by characters η of primary residues mod 8 (Ônishi's sl case uses a different twist of the curve):
  - at p = 109, two such twists vanish exactly at j = 7 and 11, which is U's pair;
  - but across 10 primes the matching twist is not consistent, and some (η, j) give implausibly many "zeros".

  The conductor was chosen by the functional-equation check at one prime and not validated per character, so these
  extra zeros are probably artefacts. **Unresolved.**

## Effect on the 109 coincidence

U's two classes at 109 are 64 and 100, that is degrees 63 = 7·9 and 99 = 11·9 of 1/sl. That is an order-12
**Galois-conjugate pair**, very likely a central L-zero (point 4). Events like this occur for about 30% of eligible
primes, not about 1/p. So:

1. the pair is fully structural;
2. T7 vanishing at the same pair needs its own twisted L-function, L(·, ψχ_jχ_{−7}), to vanish too. That is a second
   event of the same kind, at a similar rate. It is not a 1-in-p accident, and it is not explained either.

## Still open

- Pin down the exact Hecke character for sl and 1/sl: the 2-adic twist and its conductor, validated per character.
- Prove the congruence "coefficient at degree j·m ≡ (unit) × L^{alg}(1, ψ′χ_j) mod p", generalizing Ônishi's
  Theorems 4.1 and 7.1 from quartic to order-12 characters. The cl data at 12 primes support it exactly.
