# The thirteen hypotheses of the Alpöge-Claude argument, classified

A reading note, not an experiment: there is nothing to predict and no code. The source is Rubinstein's explainer:

- Part I §I.7: items 1-7 of what remains.
- Part III §III.11: the table of (H0)-(H12), Theorem M, and "which hypothesis was used where".
- §III.11 §7: the statement of (H12).
- §III.11 §8: the explainer's stress test of the bookkeeping.

The explainer's own status column is kept. The other columns are ours.

## The reduction, in one line

RH ⇐ (H12) ⇐ [(H0)-(H11) at every x in windows [Z, Z^{3/2}], with uniform constants].

- (H0)-(H11) at one scale give the main inequality (M) there. This is Theorem M, and the deduction is proved.
- (M) together with Estimates B and C gives RH. This is proved from cited theorems.
- No hypothesis is proved outright. Of the 16 rows of the table:
  - 9 are proved from named statements of the source;
  - 1 is quoted ((H7));
  - 5 are assumed ((H2), (H3), (H5), (H9), (H12));
  - 1 is mixed ((H4)).

## Table

Key to the columns:

- **Kind:**
  - B: bookkeeping or parameter sizes.
  - E: elementary in kind.
  - A: deep but of a known type (automorphic or arithmetic machinery: mass formulas, covolumes, inner-product
    formulas, trace formulas, cohomology bounds), applied in a new family.
  - N: new; no classical model was found.
- **Feeds:** which error of (M) the row's terms become (§III.11 error table): x/m, m, xm/k, k/n².
- **Break:** the explainer's control. The row is violated by 3·Err with the others kept, and the column says
  whether (M) fails.

| Hyp. | What it says | Status (explainer) | Kind | Feeds | Break | Touched by our runs |
|---|---|---|---|---|---|---|
| (H0) | parameter sizes; densities of T, T2; every translate has a word | proved from O23 (assumed) | B | — | — | RB-1: all exponents re-derived, slack 21ε/16 |
| (H1) | size of the pairing map (III.76): Gaussian size, hook product, period Ω_E | proved from 11 quoted inputs | A (inner-product formula, covolumes) + E (hook product, Stirling) | x/m, m, k/n² | fails | LIN-1 (period = Kronecker), RB-1 H1/H3 (hook product exact) |
| (H2) | level correction E_err at the level primes | assumed | A (local) | m | fails | — |
| (H3) | heights of two words compared | assumed | E | x/m, m (through the spread) | fails 1 in 5 | — |
| (H4) | level prime; count of forms (lower bound with E_cnt) | mixed | A (mass formula, Weyl dimension) | x/m, xm/k | fails | LIN-1 (linear term), RB-1 H2 (dimension formula) |
| (H5) | covolume of the first lattice of forms | assumed | A (deep) | x/m | fails | — |
| (H6)(i) | the pairing is integral on the glued lattice | proved from (Val) ← Theorem J ← **(B)** | **N** | only through (H8) | (as (H6)) | B4-1, HTH-1, MIN-1 |
| (H6)(ii) | lower bound for the slope of the glued lattice | proved from (Lat) ← (III.80) ← Theorem J ← **(B)** | **N** + A | xm/k | fails | MIN-1 (ramp as lower bound) |
| (H6)(iii) | upper bound for its largest slope | proved from (Lat) + 2 statements | A | — | fails | — |
| (H7) | the gain against the prime sum; 11 loss sums bounded | quoted | **N** (the divisibility side of (M)) | absorbed in x/m | fails | STEP-1 (Stepanov analogue), SRCH-1 |
| (H8) | mean-slope inequality for many maps | proved from (S), (I), (P), (H6)(i), (8b) | A (relative trace formula, Bessel pairing) | x/m | fails | — |
| (H9) | range of the slopes | assumed | A (rests on the denominators bound) | absorbed in x/m | fails | — |
| (H10) | δ_p ≤ 1/2 (projection loss) | proved from quoted (I) | A (residual irreducibility) | — | fails | — |
| (H11) | ranks positive | proved from named statements | A (trace formula) | — | — | RB-1 (rank costs no exponent) |
| (H12) | data with (H0)-(H11) exist at every x of windows [Z, Z^{3/2}], with uniform constants and good primes q, d | assumed; §III.1 proves the primes exist | **N** (the construction itself) | — | — | STEP-1 (the chain), RB-1 (sizes) |

Outside the thirteen, but upstream of them:

- **Hypothesis (B):** integrality of the theta kernels U·exp(±β) in height-two coordinates. It sits below (H6) and
  (H7). It is proved only for the one explicit example β (§III.12), which B4-1 reproduced.
- **Theorem G:** the Galois-cohomology bound behind the denominators. It enters (H1) through Proposition G2. It must
  cover twist index ≈ x^{398.5}, which is under the x^400 it is quoted for (RB-1).

## Classification

1. **Bookkeeping, now checked:** (H0) and the reduction itself.
   - The explainer's 40 000-case random test shows Theorem M loses nothing except in the spread.
   - RB-1 re-derived the parameter exponents.
   - These are not where RH lives.
2. **Elementary in kind:** (H3), and the algebraic parts of (H1)/(H4): the hook product, the dimension formula,
   "only the first row survives", and the factorial cancellation (II.57).
   - All of these checked exactly in RB-1 and LIN-1.
3. **Deep but of a known type:** (H1)'s quoted inputs, (H2), (H4)'s count, (H5), (H6)(iii), (H8)-(H11), and
   Theorem G.
   - These are statements of automorphic and arithmetic geometry (mass and covolume formulas, the Rallis
     inner-product formula, a relative trace formula with moment bounds, residual irreducibility, bounds for
     Selmer-type groups).
   - They are applied to an unusual family: unitary groups over E, ranks up to x^399, levels and twists up to
     x^400.
   - Each type exists classically. Whether each holds with the needed uniformity in this family is the open
     question. The explainer's list (C) records steps of Theorem G with no published counterpart.
4. **New, and the core:**
   - **(B), feeding (H6)(i)-(ii) and (H7): the divisibility side.**
     - This is the one ingredient with no classical model.
     - Our Q(i) runs (SRCH-1, LIN-1, HTH-1) showed that every classical theta or elliptic object has Gaussian size
       or full height-two divisibility, never both.
     - (B) asserts both at once, for kernels of high rank.
     - MIN-1 showed that its linked-site mechanism (the ramp, and so the "−1") is real and is a safe lower bound,
       in the one explicit β.
   - **(H12): existence and uniformity of the whole construction.**
     - It says the data exist at every scale of windows [Z, Z^{3/2}], with good auxiliary primes and constants
       independent of x.
     - Everything else is conditional on it. The explainer notes that the source's O23 gives only an unbounded
       set of admissible scales, not intervals.

## Where the weight sits

- If one asks "what would have to be checked to believe the argument", the order is:
  1. (B) for the actual kernels, at all inert primes, for d ≥ 4 (tested only for d = 2 and one β);
  2. (H12)'s uniformity;
  3. the type-3 inputs in this family, especially the trace-formula rank bound (H8), the counts and covolume (H4),
     (H5), and Theorem G at twist index ≈ x^398.5.
- Our toolkit reached the type-1 and type-2 rows completely. It reached the core (B) only in rank one and in the
  single explicit example. There it confirmed the mechanism and located the obstruction: size and divisibility do
  not coexist classically.
- None of our runs tests a type-3 row. Doing so would need the actual unitary-group construction, which is beyond
  light computation.
