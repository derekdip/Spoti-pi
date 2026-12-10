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

## Session 2026-12-10: reduction of the whole theorem to a positivity certificate
Code: `poc/ordering/spd_check.py`, `fricke_factor.py`, `qw_certificates.py`, with logs. Searches are listed at
the end.

### Step 1 (proved): crossing pairs = positive-definite pairs = "Ising" pairs
**Claim.** If A, B ∈ SL₂(R) have positive traces and det(AB − BA) > 0, then there is an inner product in
which A and B are both symmetric, hence positive definite.

**Proof.**
1. Take the inner product in which C = AB − BA is a multiple of the rotation J. This is possible because C is
   traceless with det C > 0.
2. Write A = S_A + aJ and B = S_B + bJ, with S symmetric.
3. The symmetric part of C is [J, aS_B − bS_A]. It vanishes only if aS_B⁰ = bS_A⁰, where ⁰ denotes the
   traceless part.
4. If a or b ≠ 0, step 3 forces S_A ∥ S_B, so C = 0, a contradiction. Hence a = b = 0.
5. The converse is immediate: for symmetric A and B, [A, B] is antisymmetric and nonzero, so its determinant
   is positive.

Numerical check: 95/95 random crossing pairs, `spd_check.py`.

**Corollary.** In A's orthonormal eigenbasis, A = diag(λ, 1/λ) and B is symmetric with B₁₂ > 0 (after a sign
flip of one basis vector). So both matrices are entrywise positive.
- tr W is the partition function of an Ising ring.
- The B's are ferromagnetic bonds: det B = 1 > 0 gives pq > r².
- The A-runs are site fields.
- Also 4 − μ = det C = (λ − λ⁻¹)²·B₁₂².
- Geometrically: crossing ⇔ the axes of A and B intersect (at the point fixed by the orthogonal group).

### Step 2 (proved): divisibility by μ − 4
**Claim.** For every cyclic word W and every Christoffel word C of the same composition,
tr W − tr C = (4 − μ)·Q_W(x, y, z), with Q_W ∈ Z[x, y, z], where x = tr A, y = tr B, z = tr AB.

**Proof.**
- Both traces are Fricke polynomials.
- On the hypersurface μ = 4, i.e. tr[A, B] = 2, the pair (A, B) is reducible over C: there is a common
  eigenvector. So every word's trace depends only on its letter counts, and the difference vanishes there.
- μ − 4 = x² + y² + z² − xyz − 4 (the Cayley cubic) is irreducible. So it divides the difference.

Checked symbolically for all 28 non-Christoffel words with (m, n) ∈ {(2,2), (3,2), (4,2), (5,2), (3,3), (4,3),
(5,3), (4,4)} (`fricke_factor.log`).

**Consequence.** The whole ordering theorem — min for μ < 4, max for μ > 4, tie at μ = 4 — is equivalent to the
single statement:

> **(Q⁺)** Q_W ≥ 0 (and > 0 unless W ~ C) on the representations of interest.

### Step 3 (evidence, not proof): Q_W has an explicit positive certificate
**Test.** For all 101 non-Christoffel cyclic words with (m, n) ∈ {(3,3), (4,3), (5,3), (4,4), (5,4), (6,3),
(5,5), (7,3), (6,4)}, an LP was run (`qw_certificates.py`). It asked whether Q_W is a nonnegative combination
of 1, tr(u), and tr(u)·tr(v), where u and v are positive words with |u| + |v| ≤ m + n − 2.

**Result: 101/101.**
- Single traces alone suffice for only 42 of the first 55 words tested.
- Examples:
  - Q(aaabb) = tr A;
  - Q(aabaabb) = tr(A²B);
  - Q(aaabbb) = tr A·tr B + tr AB;
  - Q(aabaababab) = 1.

**Why the certificate settles positivity.** Suppose A and B are *simultaneously conjugate to entrywise-positive
matrices*. Then every positive word has trace > 0, so each certificate gives Q_W > 0.
- By Step 1, every crossing pair with positive traces is of this kind. So, **modulo a general certificate,
  the crossing case (minimization) holds for all μ < 4**: Fuchsian, cusped (μ = 0) and cone (0 < μ < 4)
  alike.
- The same certificate gives the co-parallel maximization for co-parallel pairs that are positive in this
  sense. That recovers the Jørgensen–Smith direction, with an algebraic proof.

### What remains for a proof
1. Find the general rule that produces the certificate, and prove (Q⁺) for all words. Candidate route: induct
   along the Christoffel tree, using that the Nielsen moves (A, B) → (A^q B, A^{q+1} B) preserve μ and
   positivity.
2. Characterize which co-parallel pairs are positive. Likely those with coherently oriented disjoint axes
   (z above the "+" root).

### Literature check
No statement of "the most balanced word minimizes the trace among words in two positive-definite matrices" was
found. Related work:
- Hillar–Johnson on words in positive-definite letters ([arXiv math/0511411](https://arxiv.org/pdf/math/0511411)).
- The Ando–Hiai–Okubo trace inequalities ([Carlen–Lieb, arXiv 2203.06136](https://arxiv.org/abs/2203.06136)).
- At μ = 0 (Cohn matrices), a minimality statement for Christoffel paths exists in the Markoff literature
  ([arXiv 0809.3410](https://arxiv.org/pdf/0809.3410.pdf), [arXiv 2010.10335](https://ar5iv.labs.arxiv.org/html/2010.10335)).
- The general cone range and the uniform (4 − μ)·Q_W factorization were not found.
