# Ordering theorem in the crossing case (μ < 4): notes towards a proof (exploratory)

Context: Stage 0 #5 (`docs/app-stage0-ordering-report.md`). For A, B ∈ SL₂(R) with tr A, tr B > 2:
- if μ < 4, i.e. det(AB − BA) > 0 ("crossing"), the Christoffel word minimizes the trace in each composition;
- if μ > 4 ("co-parallel"), it maximizes the trace.

What is covered where:
- The maximization half is attributed to Jørgensen–Smith, via Laskawiec, arXiv 2406.16680. I have checked
  that only through a summary.
- The minimization half for μ < 0 follows from the stable norm of a Fuchsian one-holed torus.
- **The cone-torus range 0 ≤ μ < 4 has no proof here.** Its evidence so far is numerical: 0 violations in
  Stage 0 #5 T3.

## Two facts established tonight (exploratory, `poc/ordering/`)
**1. Swap identity (algebraic, exact).**
- tr(X·AB·Y) − tr(X·BA·Y) = tr(C·YX), with C = AB − BA.
- C is traceless, so C² = −det(C)·I.
- In the crossing case, C is an infinitesimal *rotation*. In the co-parallel case it is an infinitesimal
  *boost*.
- Numerical check: relative error < 10⁻⁶ on 3000 random cases.

**2. No spurious local extrema (`swap_landscape.py`).**
- Consider the graph of cyclic words of a fixed composition, with edges given by single adjacent swaps
  AB ↔ BA.
- For μ ∈ {−5, 1, 3, 3.9}, the only local minimum of the trace is the Christoffel class: 0 exceptions in
  176 + 3 × 528 compositions with n ≤ 14.
- For μ ∈ {4.5, 8}, the only local maximum is Christoffel: 0 exceptions in 2 × 528.
- So from any arrangement, repeatedly making a swap that lowers the trace (crossing case) must end at the even
  arrangement.

## Proof strategy this suggests
It would suffice to show the following.

**(★)** In the crossing case, every non-Christoffel cyclic word has an adjacent pair AB, with complementary
cyclic word N = YX, such that the swap lowers the trace in the right direction, i.e. tr(C·N) has a
controlled sign.

Combinatorial input: a cyclic binary word is balanced (Christoffel) iff it has no factors 0u0 and 1u1 with u a
palindrome. The natural candidate swap is at the edge of such a pair.

## Current gap
A naive balance statistic for the sign of tr(C·N) agrees in only 88%, not 100%. This statistic is the
difference in B-counts between the halves of N, compared with the sign of tr(C N).

So the sign of tr(C N) is not a simple counting function of N. The proof will need the rotation geometry of C:
- in the crossing case, the fixed points of A and B interleave on RP¹;
- tr(C N) measures how N moves the C-rotation's reference direction.

That is the analogue of the Jørgensen–Smith argument with "crossing" in place of "co-parallel". **Not
attempted further tonight.**

## Addendum: a potential-function attempt that fails (`poc/ordering/swap_potential.py`)
**Tested.** Does every non-Christoffel word have a single swap that lowers *both* the trace and the
combinatorial imbalance I(w) = Σ_L (max − min of B-counts over cyclic windows of length L)?

**Result: no.**
- About 3% of non-Christoffel words have no such swap: 92/2840 at μ = −5, 69/2130 at μ = 1, 92/2840 at
  μ = 3.5.
- So the descent paths that the "no spurious minima" fact guarantees sometimes pass through words that are
  *less* balanced in this sense.

**Consequence.** A proof of (★) cannot be a joint descent in this I. Either a different combinatorial
potential is needed (e.g. one adapted to the Christoffel tree), or the Jørgensen–Smith-style geometric
argument should be used directly.
