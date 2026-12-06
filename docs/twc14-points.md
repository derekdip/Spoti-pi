# TWC-14b — rational points behind the zeros, including p = 109 (exploratory)

Follow-up to `docs/twc14-results.md`. This part was **not preregistered**. Its criteria were fixed in
advance in conversation only: points must occur only at zeros, and controls must stay empty.

## Reduction
- χ₇ = χ₃·χ₄ and χ₁₁ = χ₃·χ₈.
- ψχ₃ is the Hecke character of the quartic twist E_D: y² = x³ − Dx over Q(i).
- D was found by matching Frobenius traces at small split primes, a check that uses no zero labels.
  The match is unique: ψχ₃ ↔ D = ±λ³ and ψχ₉ ↔ D = ±λ.
- Let L₃/Q(i) be the cubic ray class field of conductor λ (degree 6 over Q). Then:
  - the non-Q(i) part of E_{D₃}(L₃) ⊗ Q is B₇,₁₁(Q(i)) ⊗ Q, the {7,11} abelian surface;
  - the non-Q(i) part of E_{D₉}(L₃) is the {1,5} surface, which acts as the control.

**Search method.** 2-isogeny descent with x = d·a²/e², where d runs over S-units modulo squares.
Candidates are filtered through 40 degree-1 reductions, then verified in PARI: the point is on the curve,
it has infinite order, and P − σP has infinite order for σ ∈ Gal(L₃/Q(i)).

## Results
| Search | Primes | Zeros | Points at zeros | Points at non-zeros |
|---|---|---|---|---|
| Quartic twist E_{D₉} over Q(i), class {9}, p < 10⁴ | 300 | 19 | **19/19** | **0** |
| Quartic twist E_{D₃} over Q(i), class {3}, p < 10⁴ | 300 | 3 | 1/3 | 0 |
| Quadratic twist E^λ over Q(i), class {6}, p < 2·10⁴ (TWC-14 P3) | 555 | 23 | 11/23 | 0 |
| **{7,11} surface via E_{D₃} over L₃**, p < 3000, box size 3 | 99 | 27 | **2/27 (61, 109)** | **0** |
| the same at box size 4, on the 25 missed zeros + 25 controls | 50 | 25 | 0/25 | 0 |
| Control: {1,5} surface via E_{D₉} over L₃ | 99 | 0 | — | 0 non-K points |

The control surface E_{D₉} did turn up points over Q(i) at 2473 and 2857, but they come from Q(i) and
are not non-K points. Both primes are {9} zeros, where E_{D₉}(Q(i)) should have positive rank, so this
is the expected behaviour.

### The p = 109 point
- **Field:** L₃ = Q(y), with y⁶ + 8y⁴ − 2y³ + y² + 6y + 2 = 0 and i = −11/4 y⁵ + 5/4 y⁴ − 91/4 y³ + 63/4 y² − 11y − 23/2.
- **Curve:** λ = 3 − 10i and D = −λ³ = 873 − 730i, giving E: y² = x³ − Dx.
- **Point:**
  - x = −y⁵ − 67/2 y⁴ − 48y³ − 445/2 y² − 205y − 52
  - Y = −1893/4 y⁵ − 81/4 y⁴ − 10997/4 y³ + 7301/4 y² + 4453y + 2877/2
- **Checks:** the point is on the curve, has infinite order, and P − σP has infinite order.
  Reproduce with `python3 twc14_verify109.py`.

So the {7,11} abelian surface over Q(i) has **positive rank at p = 109**. By Coates–Wiles/Rubin-type
theorems for CM Hecke characters, this forces L(1, ψχ₇) = 0. That is the vanishing behind the
original "109" in U and T7.

## Caveats
- For {7,11}, sensitivity is low (2/27). Points over a degree-6 field seem to have larger height, so
  this supports "zero ⇒ point" only at 61 and 109. Across all searches there are no false positives.
- The direction "zero ⇒ point" is still BSD, which is conjectural.

## Literature (checked after the result)
- **Asai, RIMS Kôkyûroku Bessatsu B4**, "Elliptic Gauss sums and Hecke L-values at s=1" (the note was read in full):
  - For the quartic case, his referee and "several persons" suggest that α_π², the square of his
    coefficient, relates to a Tate–Shafarevich order via Gross's form of BSD. That anticipates our
    "perfect square" finding (P2) for the self-paired classes.
  - For the cubic case, he writes that vanishing "happens often … any reason or any rule is not known yet".
  - His quartic vanishing list (601, 1201, 2593, …) agrees with our {9} zeros.
- **Ônishi** (2010, cited by Goto, [arXiv 2204.04425](https://arxiv.org/abs/2204.04425)) relates |Ш| to elliptic Gauss sums, conditionally on BSD.
- **Not found:** reading the vanishing as positive rank of the cut-out abelian varieties, with explicit
  points; or the Q(√3) norm law for the order-12 pair classes. This comes from a web search by a
  helper agent plus the one note above, so it is not an exhaustive survey.
