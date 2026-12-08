# TWC-17 results — for {3} and {9}, the first descent explains the whole selection rule

Pre-registration: `docs/twc17-prereg.md` (68e82bd). Code: `poc/stepanov/twc17_selmer.py`, `twc17_y.py`,
`twc17_eval.py`. Data: `twc17_selmer_13_20000.json`, `twc17_y_*.json`, `twc17_rows.json`. Log: `twc17_eval.log`.

## Deviation from the pre-registration (method only)
- **The problem.** The first run had 45 of 1110 (p, j) cases invalid. The (1+i)-adic image had 3 classes
  instead of 4, all at p ≡ 9 mod 16. The missing class is made of local points near x = ±√D, where D is a
  2-adic square, and the random sampler never landed there.
- **The fix.** I added samples near the 2-adic square roots of D, mod π¹², and reran every prime unchanged
  otherwise. **All 1110 cases are now valid**, and none of the 1065 cases valid in the first run changed s.
  The first run is kept as `twc17_selmer_v1_*`.
- **The χ_j(1+i) sign convention** was fixed by the public zero data, as pre-registered. The other sign puts
  16 zeros outside the class.

## Pre-registered outcomes (555 primes, 1110 cases, 38 zeros)
- **T1 — PASS.** All 38 zeros have s = 1.
- **T2 — PASS.** All 576 cases in the sl/1/sl regime (p ≡ 5 mod 8) have s = 0.
- **T3 — PASS, and exact.** The cases with s ≥ 1 are exactly the Asai class: 133 cases, none outside it, and
  every Asai-class case has s = 1. Unlike {6}, where the Selmer class was twice the zero class, here
  **the first descent explains the whole selection rule**. Asai's quartic non-vanishing theorem is, in
  descent terms, the triviality of Sel^{(1+i)} outside his class.
- **T4a — PASS.** In every s = 0 cell, e takes a single value, 4 or 5, on the training primes. All test
  primes agree.
- **T4b — NOT TESTED.** The Asai cells contain no s = 0 primes, so e₀ is undefined exactly where T4b applies.
  The pre-registration listed this as a possible outcome; it is not a pass.

## The 2-adic law (training and test together; exact in all 1110 cases)
Write Y = 2^e·m² with m odd. The Y of every non-zero case has this form.

| Regime | Selmer | e |
|---|---|---|
| p ≡ 5 mod 8 | s = 0 | 4 (sl), 5 (1/sl) |
| p ≡ 1 mod 8, outside the Asai class | s = 0 | 4, or 5 when χ_j(1+i) = −1 (p ≡ 1 mod 16) or −i (p ≡ 9 mod 16) |
| Asai class | s = 1 | **L = 0, or e odd and ≥ 7** |

Values inside the Asai class:
- **{9}:** 34 zeros out of 63; the rest have e = 7 (24) or e = 9 (5).
- **{3}:** 4 zeros out of 70; the rest have e = 7 (32), 9 (25), 11, 13, 15 (3 each).

**Reading through BSD (post hoc).** In the Asai class, Sel^{(1+i)} has dimension exactly 1 beyond torsion.
So there are two possibilities:
- rank_{Z[i]} = 1, and then L = 0. TWC-14b found explicit points at all 19 {9} zeros below 10⁴.
- Ш[1+i] ≠ 0, and then |Ш[2^∞]| ≥ 4 is a square.

If the base exponent of the Asai cell is 5, then e − 5 ∈ {2, 4, …, 10} matches |Ш[2^∞]| = 4, 16, …, 1024.
On that reading, Y detects Sel^{(1+i)} exactly: **2⁷ | Y or Y = 0 ⇔ s = 1**.

**{3} against {9}.** The two classes have the same Selmer structure but very different outcomes. In the Asai
class, {9} has a zero 54% of the time and {3} only 6%, and {3} has much larger Ш, with e up to 15.
D_{3} ~ λ³ has conductor about p³ against p for D_{9}, which is consistent with the usual heuristics
(|Ш| grows with the conductor, and rank-one frequency falls). This is not tested.

## Unified picture across the self-paired classes (with TWC-16b)
| Class | Curve | Where zeros can occur | Is the first descent enough? |
|---|---|---|---|
| {9}, {3} | quartic twist E_D, (1+i)-descent | the Asai class = the Selmer class | **yes**, exactly |
| {6} | E^λ, full 2-descent | half of the Selmer class (p ≡ 1 mod 16) | no: Ш[2] is forced at p ≡ 9 mod 16 |

In all three classes, v₂(Y) beyond a base set by local data equals the 2-part of |Ш| in every non-zero case,
and the zeros sit exactly at the rank-one points of the Selmer class.

## Status and caveats
- Asai proved the non-vanishing outside the class by congruences. The divisibility statement (2⁷ | Y in the
  class) may already follow from his or Ônishi's congruences, and has **not been checked against the
  literature**.
- **Theorem-shaped claim (not proved):** for j ∈ {3, 9}, Sel^{(1+i)}(E_{D_j}/K) is non-trivial beyond
  torsion **iff** (p, χ_j(1+i)) is in the Asai class.
  - This involves only local conditions at (1+i) and λ for an explicit D, so it should be provable by hand
    from the local-image computation.
  - The proof would be: compute the image at λ (always {1, −D}) and the image at (1+i) (which depends on D
    mod π^k), then intersect with ⟨i, 1+i, λ⟩.
- The 2-exponent in the Asai cells needs an independent Ш computation (second descent) before the BSD
  reading can be called confirmed.
