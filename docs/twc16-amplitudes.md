# TWC-16 (exploratory) — what sets the amplitudes: lattice cells and 2-adic selection rules

Follow-up to TWC-15. Descriptive; not pre-registered. Code: `poc/stepanov/twc16_cells.py`, `twc16_selection.py`.

## 1. Lattice constants are exact
|L(1,ψχ_j)·L(1,ψχ_j′)| = κ_F · p^{s−1} · Y, with Y = |S_j S_j′|/p^s. For 1/sl, Y is divided by the Euler factor at 2.

- κ is the same for every class: **κ = 0.2148495568 for sl and 1/sl, and exactly 2κ for cl**. The relative spread is ≤ 2e−12.
- Smallest non-zero Y, and the allowed ratios Y / Y_min:

| Class | sl | 1/sl | cl |
|---|---|---|---|
| {7,11} | 32; any Q(√3)-norm | 64* | 16 |
| {1,5} | 32 | 64 | 16 |
| {9}, {3} | 16 / 32; **odd squares only** | 32; **odd squares only** | 16; b² or 2b² |
| {6}, {2,10}, {4,8} | — | — | 8 / 16 |

*One 1/sl prime gives 64/13, an Euler-factor artifact.

**Parity.** In sl and 1/sl, the self-paired L-values are odd multiples of a unit, so they can **never vanish**.
This is Asai's oddness theorem, and it accounts for the 0 zeros there out to p = 500 000.

## 2. Selection rules (p < 500 000, 10 329 primes)
Zeros occur only in some 2-adic classes, labelled by (ind(1+i) mod 12, p mod 16):

| Class | Where zeros can occur | Share of primes | Rate inside |
|---|---|---|---|
| {9} | p ≡ 1 mod 16 & χ₉(1+i) = 1, or p ≡ 9 mod 16 & χ₉(1+i) = i | 24% | 0.40 |
| {3} | same rule with χ₃ | 25% | 0.02 |
| {6} | **p ≡ 1 mod 16 and (1+i) a square mod λ** | 12% | 0.19 |
| {1,5} | 4 scattered zeros | — | — |
| {2,10}, {4,8} | most classes; the gaps are consistent with chance | ~80% | ~0.01 |
| {7,11} | **all classes, no rule** | 100% | 0.07–0.13 |

- The {9}/{3} rule is Asai's quartic non-vanishing theorem.
- The {6} rule is its quadratic analogue. Every j = 6 rational point found in TWC-14 (337, 577, 1153, 15313)
  lies in this class.

## 3. Consequences for the amplitude model
- **Amplitude ≈ (share of allowed primes) × f(0) × lattice cell.** The selection rules multiply amplitudes but
  leave the exponents θ unchanged, so TWC-15 is unaffected.
- **The sl / 1/sl / cl gap for {7,11} is not a selection rule.** Large-p rates run about 1 : 2.3 : 4.2,
  against cell sizes 1 : 2 : 1. Cell size explains 1/sl against sl, but cl's excess must come from a larger
  density of L-values at 0, plausibly a different local factor at 2. This is open.
- **Hypothesis for the next step:** the selection rules are 2-descent obstructions. Where Sel₂ is only as large
  as the 2-torsion forces, the rank is 0 and the L-value is non-zero. This will be tested by computing Sel₂ for
  {6} directly.
