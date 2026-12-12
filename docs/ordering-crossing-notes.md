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
- **Update (cont. 14): the crossing case μ < 4 is now proved for coprime letter counts** (swap lemma +
  existence lemma, see the last section). The case gcd(m, n) > 1 with non-periodic words is still open.
- **Update (cont. 15): gcd > 1 is also proved** via a limit argument — the crossing theorem now holds for all letter counts.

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

## Session 2026-12-10 (continued): crossing case reduced to one transfer lemma
Code: `poc/ordering/` — `transfer*.py`, `mconvex.py`, `multimod*.py`, `major_lemma.py`, `reflect_comb.py`,
`hull_*.py`.

### Setup (Ising form)
- Crossing case: A = diag(λ, 1/λ), B symmetric with positive entries.
- A cyclic word with n B's and A-runs k = (k₁…kₙ), kᵢ ≥ 0 and Σkᵢ = m, has trace
  Z(k) = tr(A^{k₁}B ⋯ A^{kₙ}B).
- Z(k) = Σ_s w(s)·λ^{⟨k,s⟩}, over s ∈ {±1}ⁿ, with w(s) ≥ 0.

### Theorem (crossing case), conditional on the Transfer Lemma — the argument is rigorous
**Transfer Lemma (TL).** If max k − min k ≥ 2, then there are a maximal site i and a minimal site j such that
Z(k − eᵢ + eⱼ) ≤ Z(k).

**Proof of the theorem from TL**, by induction on word length.
1. Apply TL repeatedly. Σkᵢ² strictly drops at each step and Z does not increase. So some composition with
   spread ≤ 1 attains the minimum, i.e. kᵢ ∈ {q, q+1} with q = ⌊m/n⌋.
2. Such words are exactly the words in A′ = A^q B and B′ = A^{q+1} B. This pair is again a crossing pair with
   positive traces:
   - μ is invariant under this Nielsen move, so μ < 4 still;
   - A′ and B′ are products of positive-definite matrices, so their traces are > 2.
3. The word is strictly shorter, so by induction the minimum among them is the Christoffel word in (A′, B′).
4. Under the Sturmian substitution a ↦ a^q b, b ↦ a^{q+1} b, that word maps to the Christoffel word in
   (A, B). ∎
5. Base cases: if one letter occurs at most once, all arrangements are conjugate.

### Evidence for TL
| test | uneven compositions | failures |
|---|---|---|
| 8 random crossing pairs, μ from −12.6 to 3.99, n ≤ 7 | 25,744 each | 0 |
| 8 extreme settings, 50-digit precision: λ → 1, very strong coupling, near-commuting, μ → 4 | 15,958 each | 0 |

**The choice of pair matters.**
- *Some* maximal-to-minimal pair always works. *Every* such pair does not: 84 failures at one parameter
  setting. The failures are a smallest run sandwiched between two largest runs, e.g. k = (0,0,0,1,2,0,2).
- Restricting to transfers between neighbouring sites fails 360 times.

### Equivalent physical form of TL
Write g(t) = Z(k + t(eⱼ − eᵢ)).
- g is convex. g(1) ≤ g(0) ⇔ P(sᵢ=+, sⱼ=−) ≥ P(sᵢ=−, sⱼ=+) in the half-transferred system.
- That is: **⟨sᵢ⟩ ≥ ⟨sⱼ⟩ for the right largest-run site i and smallest-run site j** in a ferromagnetic Ising
  ring.
- This is a magnetization-comparison inequality, of the kind proved with reflection arguments
  (Messager–Miracle-Solé).

### Routes that fail (recorded so they are not retried)
1. **Termwise majorization over spin shapes.** 60,712 failures in 5.4M checks. Shapes with many domain walls
   must be offset by shapes with few, through pq > r².
2. **Multimodularity (Hajek; Altman–Gaujal–Hordijk)** of the trace on {0,1}^N.
   - It fails for moves that change the letter counts.
   - Restricted to count-preserving swaps, it holds except at gcd > 1 compositions: 8 out of 320 cases.
3. **M♮-convexity** of Z on compositions: the exchange property fails in about 2–3% of cases.
4. **Simple reflection dominance**, i.e. fields on i's side ≥ their mirror images: no suitable reflection
   exists for about 15% of the uneven necklaces (22,578 of 152,947 with ring sizes 3–9).
5. **Convexity plus dihedral symmetry only.**
   - Z is convex and dihedral-invariant, so Z ≤ Z(k) on the hull of k's dihedral orbit.
   - A balanced point is in that hull for only 75% of the uneven necklaces (1,728 of 6,770 fail).
   - The stepwise version gets stuck for 246 of 2,034 necklaces, e.g. (0,1,0,2) and (0,0,1,0,0,2).
   - So TL genuinely needs the Ising structure, beyond convexity and symmetry.

### Status
The crossing-case ordering theorem, for all μ < 4, is now **equivalent to a single Ising
magnetization-comparison lemma (TL)**:
- the reduction is proved;
- TL is verified extensively;
- TL itself is unproved.

## Session 2026-12-10 (cont. 2): exact transfer criterion, small cases, choosing the pair
Code: `poc/ordering/` — `pq_criterion.py`, `rules.py`, `rule_stress.py`, `asym.py`, `tl_check17.py`.

### Exact criterion (proved; numerical agreement 183,680/183,680)
Split the ring at sites i and j:
- P = B A^{k_{i+1}} B ⋯ A^{k_{j−1}} B, the stretch from i to j;
- Q = B A^{k_{j+1}} B ⋯ A^{k_{i−1}} B, the stretch from j back to i.

With D = kᵢ − kⱼ ≥ 2:

  Z(k − eᵢ + eⱼ) ≤ Z(k) ⇔ P₂₁·Q₁₂ ≤ λ^{2(D−1)}·P₁₂·Q₂₁ ⇔ α(Q) − α(P) ≤ 2(D − 1),

where α(W) := log_λ(W₁₂/W₂₁) is the lopsidedness of a stretch.

**Derivation.** With A = diag(λ, λ⁻¹),
tr(A^{kᵢ−t} P A^{kⱼ+t} Q) = const + P₁₂Q₂₁·λ^{d} + P₂₁Q₁₂·λ^{−d}, where d = kᵢ − kⱼ − 2t.

**Basic facts.**
- B is symmetric, so W^T = W reversed. Hence α(reversed W) = −α(W), and **α(palindrome) = 0**.

### Consequences (proved)
- **TL holds for n ≤ 3 B's.** Every pair is adjacent, so the stretches are B, or B A^c B; both are palindromes.
  Hence the crossing-case theorem holds for every word with at most 3 B's (or at most 3 A's), for all μ < 4.
- **TL holds for n = 4 when some largest and smallest run are opposite.** Then both stretches are B A^c B.

### Obstacles
- **α is not bounded by the spread of the runs.** |α|/(max c − min c) reaches 2.26 when λ is near 1. That is
  an entropy effect from the number of possible domain-wall positions. So TL needs a joint argument about the
  two stretches, not a bound for each one separately.
- **Selection rules tested.**

  | rule | tests | failures |
  |---|---|---|
  | closest pair | 78,980 | 32 |
  | farthest pair | 78,980 | 73 |
  | "most-sandwiched max → least-sandwiched min, ties to the closest" | 78,980 | 0 |
  | same rule, 10 extreme parameter sets, n+m ≤ 17, 40 digits | 88,320 each | 27, all at one setting (A ≈ B ≈ I, λ = e^0.01) |

  At that setting, TL itself (some largest→smallest pair) still has **0 failures** (`tl_check17.py`). The
  correct selection rule depends on the parameters.

### Status
- Crossing-case theorem: proved for words with ≤ 3 of either letter.
- In general, it is equivalent to TL. TL has 0 failures in every test so far: about 205k random-parameter
  cases, about 128k extreme cases, and 88k at n+m ≤ 17.

## Session 2026-12-10 (cont. 3): applications framing, three more routes tested
Code: `poc/ordering/` — `avg_tl.py`, `pooled_major.py`, `abel.py`, `psi.py`.

### Framing: a discrete, order-resolved Golden–Thompson inequality (2×2)
- For Hermitian 2×2 matrices H_A and H_B, the slices e^{−τH_A} and e^{−τH_B} form a positive-definite
  (crossing) pair.
- The theorem says that among all orderings of m A-slices and n B-slices:
  - the evenly interleaved (Christoffel) ordering minimizes the trace;
  - the clustered ordering maximizes it.
- **Relation to known results.**
  - Golden–Thompson, tr e^{A+B} ≤ tr e^A e^B, compares only the Trotter limit with full clustering.
  - The maximum half is consistent with the known bound |tr W| ≤ tr(A^m B^n) for positive matrices.
  - The ordering-resolved minimum was not found in the literature. Sources searched:
    [Golden–Thompson overview](https://en.wikipedia.org/wiki/Golden%E2%80%93Thompson_inequality),
    [arXiv 1408.2008](https://arxiv.org/pdf/1408.2008),
    [arXiv 1406.5686](https://arxiv.org/pdf/1406.5686),
    [Carlen–Lieb 2203.06136](https://arxiv.org/pdf/2203.06136).

### Normal form (proved)
- A diagonal matrix that commutes with A can absorb the asymmetry p ≠ q of B as a uniform field shift c.
- So WLOG B ∝ I + τX, where X is the swap matrix and 0 < τ = r/p < 1 (ferromagnetic).

**Exact expansions.**
1. In τ:
   Z = const + pⁿ Σ_{j≥1} τ^{2j} Σ_{|T|=2j cut sets} 2cosh(a Σᵢ εᵢ^T (kᵢ + c)).
2. Around the rank-one end τ = 1:
   Z ∝ Πᵢ cosh(a(kᵢ+c)) · Ψ, with Ψ = Σ_σ u^{#−} Π_{switch sites} tanh(a(kᵢ+c)) and u = (1−τ)/(1+τ).
   - Numerical factorization check: constants 5.37824 and 5.37824.
   - At τ = 1 the theorem is proved: Z ∝ Πᵢ 2cosh(a(kᵢ+c)), which is Schur-convex, so it is minimized at the
     balanced k.

### Routes tested this round (all fail; recorded)
| route | tests | failures |
|---|---|---|
| Averaged transfer: sum over all largest→smallest moves | 15,796 per setting | 16–22 per bad setting |
| Pooled majorization per (number of domains j, size s) | 1,265,169 | 11,702 |
| Abel summation in τ: partial sums Δ₁ + … + Δ_J ≥ 0 | 447,520 | 1,498 |
| Ψ separately minimal at the balanced k | 450,756 | 405,023 |

Notes on the failures:
- **Pooled majorization** fails only for j ≥ 2; j = 1 is proved. So multi-domain terms with the wrong sign must
  be offset across different j. This requires τ < 1, i.e. the ferromagnetic condition, which is genuinely used.
- **Abel summation** fails e.g. at k = (0,0,0,1,0,1): Δ₁ ≥ 0 but Δ₁ + Δ₂ < 0, and later terms compensate.
- **The factorization** competes: Π cosh is minimized at the balanced k, but Ψ usually is not.

### Status
Unchanged:
- proved for ≤ 3 of either letter;
- proved for all words at τ → 0 (first order, from j = 1 majorization) and at τ = 1 (Schur convexity);
- the full crossing case is equivalent to TL, which has no counterexamples in any test.

Most promising remaining idea: interpolate between the two proved endpoints, τ → 0 and τ = 1, with a
monotonicity argument in τ.

## Session 2026-12-10 (cont. 4): monotonicity in the coupling, and generalization beyond 2×2
Code: `poc/ordering/` — `mono_tau.py`, `mono2.py`, `mono4.py`, `gen_nxn.py`, `adv3.py`, `tp_*.py`,
`pos_not_tp.py`.

### Monotonicity in the coupling (numerically confirmed; would imply the theorem)
**Normalization.** det B = 1, with B = E·e^{θX}, where E is diagonal and commutes with A, and τ = tanh θ.

**Claim.** D(θ) := tr W − tr C is **nondecreasing in θ**.
- D(0) = 0, so the claim gives D ≥ 0 for all θ, i.e. the theorem.
- Checked on 65,964 (word, a, c) combinations: 22 apparent drops in float64, **0 real drops** after a 50-digit
  recheck (`mono4.py`).

**Other normalizations fail.**

| quantity | non-monotone |
|---|---|
| ratio Z_k/Z_C, B unnormalized | 39,226 / 268,512 |
| D/τ² | 2,703 / 65,964 |
| (Z_k − Z_C)/(Z_C − Z₀) | 24,513 / 65,964 |

**Why the det-1 normalization is natural.**
- 4 − μ = (λ − λ⁻¹)² sinh²θ.
- Every word trace is increasing in θ, since e^{θX} = cosh θ·I + sinh θ·X expands with nonnegative terms.
- So if Q_W is a nonnegative combination of products of word traces (the certificate pattern, 101/101 up to
  length 10), then D = (4 − μ)·Q_W is a product of nonnegative increasing functions, hence increasing.
- **The certificate conjecture implies the monotonicity.** A proof of either gives the crossing case.

### Generalization to d×d: positive-definite is the wrong class
**Counterexample (exact, rational entries).** In 3×3, with A and B positive definite (checked by Sylvester's
criterion), tr(aaaababbb) = −109,942.5 < tr(aabababab) = 70.56 (`adv3.py`).
- This is consistent with Hillar–Johnson: in d ≥ 3, words in positive-definite letters can have negative
  trace.
- **The maximum half survives**: an adversarial search found no word beating the clustered one. That is
  consistent with the known log-majorization bound tr W ≤ tr(A^m B^n).

**Right class (conjecture): "chain" pairs.** A positive diagonal (site fields), B **totally positive**, and
either B symmetric or A's diagonal monotone. This is a d-state chain with a TP transfer kernel. In 2×2 it is
exactly the crossing case.

Random sampling, words of lengths 7–10:

| class | d = 3 | d = 4 |
|---|---|---|
| symmetric TP B, any field order | 0 / 3,500 | 0 / 3,500 |
| non-symmetric TP B, monotone fields | 0 / 3,500 | 0 / 3,500 |
| non-symmetric TP B, unordered fields | **29 / 3,500** | **53 / 3,500** |
| Gaussian-kernel (symmetric TP) chains, d = 3, 4, 5 | 0 / 2,100 each | |

- In the failing class the failures are real: the balanced word loses by up to 0.9%.
- **Total positivity is essential.**
  - Entrywise-positive B that is not TP: 223/1,600 (d = 3) and 227/1,600 (d = 4) fail.
  - Symmetric positive non-TP B: 504/2,736 fail.
  - A and B both TP but A not diagonal: about 50% fail.
- **Caveat.** Nelder–Mead/Powell adversarial searches did not even find the known failures. So the "0" counts
  for the good classes rest on random sampling, not on adversarial search.

### Candidate statement (conjecture)
Let A = diag(e^{h₁}, …, e^{h_d}) and let B be totally positive, with either B = Bᵀ or h₁ ≤ … ≤ h_d. Then among
cyclic words with m A's and n B's:
- the Christoffel word minimizes the trace;
- the clustered word AᵐBⁿ maximizes it.

The d = 2 case is the crossing half of the ordering theorem.

**Possible proof tools.**
- The k-th compound of a TP chain pair is again such a pair (diagonal × TP).
- This suggests reducing d×d to the 2×2 structure via compounds and Karlin's variation-diminishing theory.

## Session 2026-12-10 (cont. 5): the crossing case reduced to a combinatorial majorization lemma
Code: `poc/ordering/` — `coefpos.py`, `sc_test.py`, `spos.py`, `segform.py`, `seg_major*.py`.

### Step A: normal form for every crossing pair (proved)
Start from A = diag(λ, λ⁻¹) and B = [[p, r],[r, q]] with pq − r² = 1.
1. Conjugating by a diagonal matrix gives B ≅ [[p, r²],[1, q]].
2. That is diagonally conjugate to q·diag(q⁻², 1)·B′_s *(corrected after review: not equal — the off-diagonals differ; the diagonal conjugation commutes with A, so traces are unaffected)*, with B′_s := [[1+s, s],[1, 1]] and **s = r²**.
   - Check: t′ = q⁻² and γ = q give det = 1, the right off-diagonal product, and t′γ(1+s) = (1+r²)/q = p.
3. The scalar q and the factor λ^{−kᵢ} are common to all words of a given composition, so they cancel in
   comparisons.
4. Hence, up to such common factors, tr W = tr Πᵢ (diag(zᵢ, 1)·B′_s), with zᵢ = t·ρ^{kᵢ}, ρ = λ², t > 0.
5. Also 4 − μ = (λ − λ⁻¹)²·s.

### Step B: segment formula (proved; checked exactly with rational z)
tr W = Σ_{L=0}^{n} s^L e_L(z), where

  e_L(z) = Σ_{M ⊂ bonds, |M| = L} Π_{segments σ of M} ( Σ_{nonempty suffixes R ⊆ σ} Π_{i∈R} zᵢ ).

- *Proof.* Expand every (1+s) on a ++ bond. A configuration contributes s^{#(+→−) + #chosen ++ bonds}. Mark
  those bonds: inside each segment between marked bonds, the + sites form a nonempty suffix.
- Equivalently, e_L = Σ_R binom(|R| − j(R), L − j(R)) Π_{i∈R} zᵢ, summed over sets R with j(R) arcs.

### Step C: from a majorization lemma to the theorem (proved, given CML)
Fix L and r. Define the multiset

  𝓜_{L,r}(k) := { K_R(k) = Σ_{i∈R} kᵢ : (M, R) valid, |M| = L, |R| = r }.

- Its size does not depend on k.
- Its total Σ K_R does not depend on k either: the structure is rotation-invariant, so each site lies in equally
  many R.
- The coefficient of t^r in e_L is Σ_{K ∈ 𝓜_{L,r}} ρ^K.

> **Combinatorial Majorization Lemma (CML).** For every L and r, 𝓜_{L,r}(Christoffel) is majorized by
> 𝓜_{L,r}(k), for every k with the same composition.

**CML implies the crossing theorem.**
1. ρ^K is convex, so Karamata's inequality gives coefficientwise e_L(k) ≥ e_L(C), for every t > 0 and ρ > 0.
2. Hence tr W − tr C = Σ_L s^L (e_L(k) − e_L(C)) ≥ 0 for all s > 0, i.e. for all crossing pairs, all μ < 4.
3. Bonus: every coefficient in s = sinh²θ is nonnegative, so the det-1 gap is increasing in the coupling. That
   is the monotonicity conjecture.

### Evidence
| statement | checks | failures |
|---|---|---|
| Taylor coefficients of D in x = tanh²θ are ≥ 0 | 1,252,500 | 0 |
| Coefficients of E(s), s = sinh²θ, are ≥ 0 | 2,699,275 | 0 |
| Segment inequality e_L(k) ≥ e_L(C) | 2,482,800 | 0 |
| **CML** per (L, r), n ≤ 8, n + m ≤ 13 | **151,470** | **0** |

The single-sign-change property of Δ_j fails (33,354 / 2,699,275, pattern + − +, e.g. Δ ∝ (1, −2, 1)). That
is why the argument goes through coefficient positivity rather than sign patterns.

### Status
**The crossing case, all μ < 4, is now equivalent to CML, given Steps A–C.** CML is a finite combinatorial
statement about Christoffel words: suffix-unions over L-segmentations of the ring. It involves no
analysis.

Natural proof attempts:
- induction along the Christoffel tree, using the Sturmian morphisms;
- a direct transport (Hall-marriage) construction pairing the sums for k with those for the balanced word.

### CML: larger rings and a cleaner form
**More evidence.** n ∈ {9, 10}, n + m ≤ 16: **935,694 per-(L, r) checks, 0 failures** (`seg_major_big.py`). The
total is now about 1.09M checks with no failure.

**Interval form (equivalent).** A valid (M, R) is the same thing as L nonempty, pairwise disjoint intervals
I₁, …, I_L in cyclic order, where neighbouring intervals may touch. Then K_R = Σᵢ (window sum over Iᵢ).

**Discrepancy form.**
- Write prefix sums as P(x−1) = xα − δ(x), with α = m/n.
- Then K_R − rα = Σᵢ ( δ(startᵢ) − δ(endᵢ + 1) ), an alternating sum of δ at the 2L interval boundaries.
- Christoffel: δ_C(x) = {xα + const}. Its values are equally spaced, and its range is < 1.
- Any other word: δ_k = δ_C + h, with h integer-valued and δ(x+1) − δ(x) ∈ α − Z_{≥0}.

**CML in this form.** Among all admissible discrepancy functions, the one with range < 1 gives the least spread
(in majorization order) multiset of alternating boundary sums, for every (L, r).

**Useful facts for a proof.**
- A unit transfer of one A between runs changes δ by ±(the indicator of an interval).
- The partial sums of a boundary pattern over any interval lie in {−1, 0, 1}.
- So each transfer moves every value of the multiset by at most 1.

## Session 2026-12-10 (cont. 6): the cleanest form — the arc-weighted convex-order lemma G_q
Code: `poc/ordering/` — `cml_struct*.py`, `h_lemma.py`, `gq_lemma.py`.

### Exact resummation (proved)
Summing the segment expansion over L gives, for every crossing pair in normal form,

  tr W ∝ Σ_{R ⊂ Z_n} τ^{|R|} · q^{j(R)} · ρ^{K_R(k)},  with q = s/(1+s) ∈ (0, 1), τ = t(1+s) > 0, ρ = λ² > 1.

Here j(R) is the number of arcs of R and K_R = Σ_{i∈R} kᵢ.
- This uses Σ_L s^L binom(r−j, L−j) = s^j (1+s)^{r−j}.
- Physically, q is the domain-wall fugacity, and **q < 1 ⇔ ferromagnetic ⇔ crossing**.

So the crossing theorem is exactly the statement that, for every r, τ, ρ and q ∈ (0,1),
Σ_{|R|=r} q^{j(R)} ρ^{K_R} is minimized by the Christoffel word.

### Lemma G_q (conjecture; implies the theorem; weaker than CML)
> For each r and each q ∈ (0, 1], and every convex φ:
> Σ_{|R|=r} q^{j(R)} φ(K_R(k)) ≥ Σ_{|R|=r} q^{j(R)} φ(K_R(C)).

- The weighted totals Σ q^j K_R are equal for all k, by rotation invariance.
- So G_q is a convex-order (weighted majorization) statement.

**Relations to other statements.**
- CML implies G_q: the weights q^j are positive combinations of the CML weights binom(r−j, L−j).
- G_q with φ = ρ^K *is* the theorem.

**Endpoints (proved).**
- q → 0: single windows, where balanced window sums take two adjacent values.
- q = 1: all r-subsets. The multiset depends only on the values of k, not their order, so Schur convexity applies.

**Evidence.** n ≤ 11, n + m ≤ 17, all r, q ∈ {0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99}, all thresholds:
**6,124,776 checks, 0 failures**.

### Routes ruled out this round
| route | failures |
|---|---|
| Single global max→min transfer reducing every multiset at once | 26 / 3,271 |
| Same, per-(L, r) (local paths) | 34 / 62,560 |
| Single-crossing CDFs | 28 / 73,722 |
| "At most J arcs" with uniform weights (layer-cake decomposition of CML), e.g. k = (0,0,0,1,0,1), r = 3, J = 2 | 2,690 / 3,552,964 |

- Hence the geometric weights q^j matter: few-arc sets, where the balanced word is perfectly flat, must
  dominate.
- Per-shape and per-(j, r) pooling also fail (earlier sessions). So G_q genuinely needs cross-j cancellation
  with weights decreasing geometrically in j.

### Remaining target
Prove G_q. Equivalent lattice-path form:
- k is a staircase; K over a union of j horizontal intervals is the total rise over them;
- sets are weighted by q^{#intervals};
- claim: the staircase hugging the line of slope m/n has the least spread total-rise distribution.

For first-level-balanced k (values {q₀, q₀+1}), the multiset is the same at q = 1, so only the arrangement
matters. So it suffices to prove G_q for binary words, if a reduction to that case can be made rigorous.

## Session 2026-12-10 (cont. 7): reduction paths for G_q (exploratory, post-hoc)

Goal: prove G_q by induction along a path of local moves from any run vector k to the
Christoffel one, each move weakly reducing the q^j-weighted K_R distribution in convex order
(per r, q). Grid: n ≤ 10, n+m ≤ 15, q ∈ {0.05, 0.3, 0.6, 0.9}. Scripts: `poc/ordering/gq_paths*.py`.

| step tested | result |
|---|---|
| (a) uneven k (spread ≥ 2): some single max→min unit transfer reduces | **fails as written**: 268/715,508 |
| (a′) … or two successive max→min transfers | 246 of the 268 fixed; 22 left |
| (a″) the 22 left: all periodic (e.g. (0,2,0,2,0,2), r=2,4, q≤0.3); same transfer applied in every period copy | 22/22 fixed |
| (b) binary non-Christoffel: some single swap lowering V = Σ_windows (W−ℓα)² reduces | **fails as written**: 9/44,316 (r,q) cases; 14 word-cases incl. m≥n/2 |
| (b′) the failures: all periodic (gcd(m,n) > 1), all at q = 0.05; two swaps with net V decrease | 14/14 fixed |

Reading: every obstruction to a one-step local path is a **periodic word**. For primitive
(gcd = 1 relative to its period) words, one local move always sufficed on this grid. The
natural repaired conjecture:

**Path conjecture (P).** If k is not Christoffel, there is a move — a single unit transfer
(max→min for uneven k; V-decreasing swap for 0/1 k), applied simultaneously in every copy of
k's minimal period — that weakly reduces the q^j-weighted K_R distribution for every r.

(P) for (a) is supported by (a)+(a″); for (b) the periodic failures were fixed by two swaps,
the periodic-symmetric version for (b) is not yet tested. (P) ⇒ G_q ⇒ theorem. Not proved.

### (P) tested as stated (`poc/ordering/gq_P.py`)

Single move, applied in every copy of the minimal period; uneven k: max→min unit transfer;
0/1 k: swap with strict V decrease. Same grid.

| class | failures |
|---|---|
| uneven k, per (r, q) | **0 / 715,508** |
| binary non-Christoffel k, per (r, q) | **0 / 45,172** |

Why (P) suffices (proved, given (P)): convex order is transitive. Uneven moves strictly lower
Σk_i², so they terminate at spread ≤ 1 (a 0/1 word after subtracting the floor, which shifts
every K_R by r·⌊m/n⌋ and changes nothing). Binary moves strictly lower V and stay binary, and
(P) gives a move at every non-Christoffel word, so the chain ends at the Christoffel word.
Hence (P) ⇒ G_q ⇒ ordering theorem (crossing case). Open: prove (P), and in particular why
period-symmetric moves are needed (single moves fail only on periodic words).

## Session 2026-12-10 (cont. 8): exact single-move criterion; uniform moves

**Pairing lemma (proved).** Move one unit i→j with D = k_i − k_j ≥ 1. Subsets containing
both or neither of i, j keep their K. Pair R ∋ i ∌ j with R' = R − i + j; then
K_{R'} = K_R − D, the move sends (K_R, K_{R'}) → (K_R − 1, K_{R'} + 1), and the weighted mean
is preserved (the dihedral reflection swapping i, j preserves arc counts). Testing against
(x−T)_+ for integer T gives: the move weakly reduces the q^j-weighted K_R law iff for all T

  Σ_{R∋i∌j, K_R ≥ T+D} q^{arcs(R−i+j)}  ≤  Σ_{R∋i∌j, K_R ≥ T+1} q^{arcs(R)}.

Agreed with the direct convex-order test on 159/159 random cases (`gq_rule.py`). D = 1
(binary swap) and D ≥ 2 are the same formula. At q = 1 it holds trivially for D ≥ 1.

**Adjacent swap (j = i+1, binary).** arcs(R−i+j) − arcs(R) = +1 if i−1 ∈ R, i+2 ∉ R (class A);
−1 if i−1 ∉ R, i+2 ∈ R (class B); else 0. The criterion becomes

  Σ_{R∈B, K_R ≥ T+1} q^{arcs(R)−1}  ≤  Σ_{R∈A, K_R ≥ T+1} q^{arcs(R)}   for all T.

The natural injection B → A, R ↦ R − (i+2) + (i−1), raises K by k_{i−1} − k_{i+2} and lowers arcs
by [i−2 ∈ R] + [i+3 ∉ R]; it is weight-sufficient except when i−2 ∉ R and i+3 ∈ R. So it is
not a proof as it stands.

**Uniform moves (empirical, n ≤ 11 binary / n+m ≤ 14 uneven, q ∈ {.05,.3,.6,.9}).**

| claim | result |
|---|---|
| some single period-symmetric move works for **all r and q at once** | 0 failures / 2,312 rotation classes |
| primitive binary non-C: some **adjacent** V-decreasing swap works for all r, q | 0 / 369 |
| adjacent swap patterns x10y→x01y, good/total | 1100: 456/468; 0100: 204/206; 1101: 204/206; 0101: 0/18 |
| primitive uneven: some **nearest** max→min pair works | fails 16/2,213 (e.g. (0,1,2,0,2,1)) |

Strengthened conjecture (P*): for every primitive non-Christoffel word, one move works
uniformly in (r, q); for binary words an adjacent swap with pattern ≠ 0101 works. No local
pattern works alone, so a proof must pick the swap using the word's global (Rauzy /
continued-fraction) structure.

## Session 2026-12-10 (cont. 9): A/B duality and the window-majorization order (exploratory)

Each word W in {A,B} has two run descriptions: kA (A-runs between B's) and gB (B-runs between
A's), gap sequences of each other. An adjacent letter swap AB ↔ BA is an adjacent unit transfer
in **both**. "Safe" = weak q^j-weighted convex-order reduction for every r and every
q ∈ {.05,.3,.6,.9}. All tests below use necklaces.

| test | result |
|---|---|
| adjacent swap: safe in kA ⇔ safe in gB (`gq_dual.py`, N ≤ 13) | **7,898 / 7,898 agree** |
| non-C words with no safe adjacent swap | 11 / 1,329, all periodic (e.g. 00110011) |
| simple joint-table duality (r,K,j) ↔ (K,r,j) etc. (`gq_duality.py`) | none (4/408) — the agreement is not a relabelling |
| adjacent swap safe ⇔ for every length ℓ the multiset of A-counts of length-ℓ cyclic windows of W′ is majorized by that of W (`gq_word.py`, N ≤ 12) | **3,886 / 3,886**; V_W decrease is neither necessary nor sufficient |
| **(WM)** any pair: W′ window-majorized by W at every ℓ ⇒ W′ ≤ W in G_q order (`gq_wm.py`, N ≤ 11) | **0 failures / 2,066 pairs** |
| G_q order ⇔ window majorization, all ordered pairs (`gq_wm2.py`, N ≤ 10) | **1,740 / 1,740 agree** |

**Reading.** On this grid the q^j-weighted G_q order is *exactly* the window-majorization
order on words, which is manifestly A/B symmetric (an A-count c in a length-ℓ window is a
B-count ℓ−c). The Christoffel word is window-majorized by every word with the same letter
counts (its length-ℓ window counts take the two values ⌊ℓα⌋, ⌈ℓα⌉ with fixed total ℓ·#A), so

**Conjecture WM.** If W′ is window-majorized by W at every length, then the q^j-weighted K_R
law of W′ is convex-order below that of W for every r, q ∈ (0,1] — hence tr W′ ≤ tr W for
every crossing pair.

WM restricted to (C, W) is G_q; general WM is the natural strengthening, and the converse
also held. This removes the need for move paths, and the periodic obstructions disappear.
Suggested proof shape: write Σ_R q^{j(R)} φ(K_R) as a positive combination of
Σ_windows ψ_ℓ(count) with ψ_ℓ convex, plus order-invariant terms. Caveat: the q grid has 4
values; at q→0 this should reduce to the proved τ→0 window statement.

## Session 2026-12-10 (cont. 10): toward a proof of WM

Notation: word W of length N with n B's; k = kA (A-runs after each B, indices mod n);
N_L(b) = # length-L cyclic windows of W with b B's.

**Lemma 1 (window identity; proved, and checked 42,996/42,996 in `wm_proof.py`).** For
1 ≤ r < n and integer T ≥ 0,

  Σ_{i} (k_i + … + k_{i+r−1} − T)_+  =  Σ_{length-(r+T) windows w} (r − #B(w))_+ .

Proof. The arc of r B-indices starting at B_i has K ≥ t ⟺ the length-(r+t) window
starting at B_i has ≤ r B's. Let M_L(b) = # windows of length L *starting at a B* with b
B's. Splitting off the first letter gives M_L(b) − M_L(b+1) = N_L(b) − N_{L−1}(b), so
Σ_{b≤r} M_L(b) = S_L − S_{L−1} with S_L = Σ_b N_L(b)·min(b, r). Summing over t ≥ T
telescopes to N·r − S_{r+T} = Σ_w (r − #B(w))_+. ∎

Since (r − b)_+ is convex, window majorization at length r+T makes the right side weakly
decrease.

**Corollaries (proved).**
1. WM for one-arc subsets (the q → 0 leading order of G_q) holds.
2. r = 1: Σ_i (k_i − T)_+ = # all-A windows of length T+1, so W′ ≤_wm W ⇒ kA′ ≺ kA
   (majorization of the run vector); by A/B symmetry, also gB′ ≺ gB.
3. q = 1 endpoint of WM: Σ_{|R|=r} φ(K_R) is symmetric and convex in k, hence Schur-convex.
   With 2, this gives WM at q = 1.

**Lemma 2 (cut decomposition; proved).** Put x = √q/(1−√q). Every cut set C of the n bonds
between cyclically consecutive B-indices containing the 2j boundary bonds ∂R of R
contributes x^{|C|}, so Σ_{C ⊇ ∂R} x^{|C|} = x^{2j}(1+x)^{n−2j} ∝ q^{j}. Hence

  (1+x)^n Σ_{|R|=r} q^{j(R)} φ(K_R) = Σ_C x^{|C|} Σ_{R union of C-blocks, |R|=r} φ(K_R).

Group C by its cyclic block pattern β (a composition of n, with all n rotations). Then G_q at
every q ∈ (0,1] follows from

**Block lemma (conjecture).** For every block pattern β and r, the multiset
F_β(W) = {Σ_{s∈S} κ_s : rotation, S ⊆ blocks, Σ_S β_s = r} (κ_s = A-count of block s) is
majorized for W′ ≤_wm W.

| check | result |
|---|---|
| block lemma, all β, all WM pairs N ≤ 10 (`wm_blocks.py`) | **0 failures / 22,294** |
| fixed j, uniform weights, WM pairs | fails 717/2,805 at j=2 — j-mixing is essential |

What is proved for the block lemma:
- **≤ 3 blocks:** every admissible S is a cyclic interval of blocks, i.e. a single arc, so
  Lemma 1 applies.
- **All blocks size 1:** this is corollary 3.

The first open case is 4 blocks with S = {1,3} (two separated arcs).

Status: WM ⇐ block lemma, with the endpoints q→0 (leading order) and q=1 proved, and
patterns with ≤ 3 blocks proved. Fail-as-written record: per-j monotonicity is false.

## Session 2026-12-10 (cont. 11): the 4-block case — block lemma fails; cut-count lemma

**Block lemma: fails as written.** The 0/22,294 above was a small-grid artifact. Findings:
- In the dense view (n > m) pure two-arc patterns fail even at N ≤ 11 (`wm_4b.py`); the
  sparse view has no pure two-arc patterns until n ≥ 8.
- Sampling sparse words, N = 14–20, n = 6–10, adjacent WM swaps (`wm_4c.py`):
  - pure S={1,3} orbits fail 420/1,762;
  - block lemma (≤ 6 blocks) fails 7,669/214,957 (e.g. β = (1,2,2,3), r = 3).
- WM itself on the same kind of pairs (G_q directly, q ∈ {.02,.05,.1,.3,.6,.9}; `wm_big.py`):
  **0 / 59,850**. So WM survives; the per-pattern split is too fine.

**Cut-count lemma (conjecture), H_c.** Group Lemma 2 by |C| = c instead of by pattern:

  H_c(φ) = Σ_{|R|=r} binom(n − 2j(R), c − 2j(R)) · φ(K_R),   G_q ∝ Σ_c x^c H_c.

Each H_c monotone under WM ⇒ WM at every q.

| c | content | status |
|---|---|---|
| 2 | windows | proved (Lemma 1) |
| 3 | (n−2)·windows | **proved** (Lemma 1) |
| 4 | binom(n−2,2)·windows + two-arc sets | open — the real "4-block case" |
| n | all subsets with weight 1 | proved (corollary 3) |

Test (`wm_Hc.py`, 2,042 WM swap pairs, N = 10–20): **0 failures for every c = 2…10**
(≈47k checks).

**Two-arc domination (empirical, `wm_dom.py`).** With F_j(T) = Σ_{|R|=r, j(R)=j} (K_R − T)_+ and
Δ = W′ − W for a WM adjacent swap: in 94,603 threshold checks, ΔF_2 > 0 never occurs with
ΔF_1 = 0, and

  max ΔF_2 / (−ΔF_1) = ⌊n/2⌋ − 1   (n = 4..10: 1,1,2,2,3,3,4),

far below the binom(n−2,2) H_4 supplies. Conjecture: ΔF_2(T) ≤ (⌊n/2⌋ − 1)(−ΔF_1(T)).
For an adjacent swap only R separating the two swapped indices change (K moves by ±1). That
locality, plus a count of where the second arc can sit (≈ ⌊n/2⌋ − 1 positions), is the
suggested proof route. Its scope is adjacent WM swaps; general WM pairs and the path
existence (periodic words) would still be needed for the theorem by this route.

## Session 2026-12-10 (cont. 12): WM = one-arc order; path form of adjacent swaps

**Proposition A (proved; checked 1,740/1,740, `wm_path.py`).** W′ ≤_wm W ⟺ for every r the
one-arc multiset {k_s + … + k_{s+r−1}} of W′ is convex-order below that of W.
Proof: by Lemma 1, the one-arc tail functional at (r, T) is Σ_w ψ_r(#B(w)) over windows of
length r+T, with ψ_r(b) = (r − b)_+. For a fixed length ℓ, every T ≥ 0 with r ≤ ℓ is
reachable. On the attainable b-range, {(r − b)_+ : 1 ≤ r ≤ n−1} together with affine functions
spans the convex functions, and window sums of affine functions are word-independent. ∎

So the theorem is now: **the q → 0 (one-arc) order implies the q-weighted order for every
q ∈ (0,1]**, applied to (C, W). The C-minimality of the one-arc order is trivial.

**Proposition B (proved; checked 16,075/16,075).** The adjacent transfer k_i → k_i − 1,
k_{i+1} → k_{i+1} + 1 (one A moved past B_{i+1}) is a WM move ⟺ the path D_r = Σ_{t<r} d_t,
d_t = k_{i−t} − k_{i+1+t}, satisfies D_r ≥ 1 for 1 ≤ r ≤ n−1.
Proof: by A, only the two windows ending at i and starting at i+1 change, and their pair is
contracting iff D_r ≥ 1. Note d_{n−1−t} = −d_t, so D_{n−r} = D_r and D_n = 0: a strictly
positive symmetric excursion.

**Reflection pairing (proved).** σ: p ↦ 2i+1−p swaps i ↔ i+1 and preserves arcs. Every R ∋ i ∌ i+1
pairs with σR, both have equal weight q^{j}, and the move sends (x, y) = (K_R, K_{σR}) →
(x−1, y+1) with x − y = δ(R) = Σ_{t∈S} d_t (S = R in left coordinates t = i − p), i.e. a sum
of increments of D over the arcs of S. Tail test: for every T,

  Σ_{bad: δ≤0, x ≤ T ≤ y} q^{j} ≤ Σ_{good: δ≥2, y < T < x} q^{j}.

Single arcs are always good (D_r ≥ 1); multi-arc S can be bad when D rises over S's later
arcs, e.g. two arcs: δ = D_a + D_g − D_{g+c}.

**Fail as written (`wm_abel.py`).** Cumulative "≤ J arcs, uniform" monotonicity for adjacent
WM swaps fails 148/4,515 at J = 2 (21 at J=3, 1 at J=4), so an Abel/fewer-arcs pairing cannot
work. The cut-count weights binom(n−2j, c−2j) (H_c, 0 failures) are essential, not just
q^j decay.

**Next target.** Prove H_c for adjacent WM swaps in the path form: bad multi-arc pairs at
level T are covered by good pairs with multiplicities binom(n−2j, c−2j), using only
"D positive symmetric excursion".

## Session 2026-12-10 (cont. 13): the swap lemma (proved) and the coprime reduction

### Swap lemma (proved)

**Statement.** Let a single adjacent move (one A moved from run i to run i+1) be a WM move,
i.e. (Prop. B) D_r ≥ 1 for 1 ≤ r ≤ n−1. Then for every c, every r and every convex φ, H_c
weakly decreases. Hence (Lemma 2) the q^j-weighted K_R law decreases in convex order for every
q ∈ (0,1] and every r, and tr W decreases for every crossing pair.

**Proof.**

*Reduction.* Use left coordinates t = i − p (mod n): t = 0 is the run losing a unit,
t = n−1 the run gaining it, ℓ_t = k_{i−t}, d_t = ℓ_t − ℓ_{n−1−t}. H_c is a uniform sum over
configurations (C, S): C a c-set of bonds ((t,t+1) and the special bond b* = (n−1,0)), S a
union of C-blocks, |S| = r. Only two classes change:
- L (0 ∈ S, n−1 ∉ S): x = Σ_S ℓ drops by 1;
- R (n−1 ∈ S, 0 ∉ S): x rises by 1.

Both classes force b* ∈ C. For ψ_T = (· − T)_+ the change is #{R : x ≥ T} − #{L : x ≥ T+1}.
Means are preserved (the reflection σ: t ↦ n−1−t is a bijection L ↔ R). So it suffices to
give an injection Φ: R → L with x(Φ) ≥ x + 1.

*The map.* Pair t with n−1−t. For (C, S) ∈ R let m be the least t ≥ 1 such that
- pair t is symmetric (t, n−1−t both in S or both out — automatic at the self-paired
  middle when n is odd), or
- both bond (t−1,t) and its mirror (n−1−t, n−t) lie in C,

or m = n/2 if neither happens before the middle (n even). Φ reflects S and C on the outer
region O = [0,m) ∪ [n−m, n): t ↦ n−1−t on positions, (t,t+1) ↦ (n−2−t, n−1−t) on bonds inside
O and on the two border bonds (which are swapped). S and C are fixed in the middle.

*Facts.*
1. For t < m all pairs are "anti" with the same orientation (0 ∉ S ∋ n−1 at t = 0). An
   orientation switch between t−1 and t would make both (t−1,t) and its mirror boundaries of
   S, hence both in C, contradicting minimality of m.
2. Φ(C,S) is a configuration. Inside O, boundaries and cuts are mirrored together. At the
   borders: if pair m is symmetric, S″ has a boundary at (m−1,m) iff S had one at the mirror
   bond, which is then in C, and its image (m−1,m) is in C″ (same on the other side). If both
   border bonds are cuts, they remain cuts.
3. |S| and |C| are preserved, b* stays a cut, and Φ(C,S) ∈ L.
4. m is unchanged by Φ (symmetric pairs and "both mirror bonds cut" are reflection-invariant),
   so Φ is an involution R ↔ L.
5. x(Φ) − x = Σ_{t<m} (ℓ_t − ℓ_{n−1−t}) = D_m ≥ 1. ∎

Mechanical check (`wm_bij.py`): 27,233 random R-configurations — validity, |C|, |S|,
involution and gain = D_m: 0 violations.

**Corollary (proved).** If W′ is obtained from W by a chain of adjacent letter swaps, each a
WM move, then tr W′ ≤ tr W for every crossing pair (μ < 4), and the q^j-weighted K_R laws
decrease in convex order.

### Existence of WM swaps (empirical; `wm_exist.c`, all primitive necklaces N ≤ 22)

| N | primitive unbalanced | with no adjacent WM swap |
|---|---|---|
| 3–15, 17, 19, 21 | all | **0** |
| 16 / 18 / 20 / 22 | 4,072 / 14,526 / 52,369 / 190,547 | 6 / 8 / 43 / 64 |

All stuck words have gcd(#1, N) > 1, where the Christoffel target C = C′^d is periodic.

**Coprime case.** If gcd(#A, #B) = 1, every word with those counts is primitive, and WM moves
strictly lower Σ squares of window counts, so chains terminate at C. Thus

  **ordering theorem (μ < 4), coprime letter counts ⇐ Existence lemma:** every unbalanced
  cyclic word with coprime letter counts has an adjacent swap "10" → "01" whose left reading
  beats its right reading strictly at every length 1..N−1 (Prop. B in word form).

The lemma is verified for all N ≤ 22. **Not proved.** It is a pure combinatorics-on-words
statement.

### gcd > 1 (open; fail-as-written records)
- Non-adjacent σ-dominant transfers (`wm_gen.py`): transfer a→b with every arc ∋ a ∌ b
  having K ≥ K(mirror) + 1. The bijection is expected to extend with two growth fronts —
  this is **not** checked. These transfers rescue 49 of the 57 stuck words (N ≤ 20).
- 8 words are **local minima of WM under every single transfer**, in both views
  (`wm_gen2.py`), e.g. (0011)³0101, (0011)⁴0101 and (00011)³00101: of the form
  U^{d−1}·C′ with U another block of the same content. So no chain of WM single moves reaches
  C from them.
- The theorem still holds for all 8 (G_q(C) ≤ G_q(W), 7 values of q, both views:
  0 failures, `wm_hard.py`). A gcd > 1 proof needs a block-level argument (e.g. treat U and
  C′ as two letters X, Y and compare tr X^{d−1}Y with tr Y^d) or a direct proof of WM.

## Session 2026-12-10 (cont. 14): existence lemma proved — THEOREM for coprime letter counts

### Existence lemma (proved)
*(Convention, added after review: letter 1 = A, so "10"→"01" is "A B_{i+1}" → "B_{i+1} A", the
transfer i → i+1 of the swap lemma. The other labeling reduces to this by word reversal:
tr(rev W) = tr(Wᵀ) = tr W, since A is diagonal and B symmetric.)*

Let W be a cyclic binary word of length N with m ones, α = m/N, and
h(t) = #{ones in W_0..W_{t−1}} − tα (periodic, since h(N) = 0).

1. **Window walk as a second difference.** For the bond between positions x−1 and x, the
   word-form walk of Prop. B is
     P_x(ℓ) = c(W[x−ℓ, x−1]) − c(W[x, x+ℓ−1]) = 2h(x) − h(x−ℓ) − h(x+ℓ),
   an integer because the α-terms cancel. (Only the two windows ending at x−1 and starting at
   x change under the swap, so "WM swap ⟺ P_x(ℓ) ≥ 1 for 1 ≤ ℓ ≤ N−1" is Prop. B in word form.)
2. **Coprime ⇒ distinct heights.** If gcd(m, N) = 1, then tα mod 1 are distinct for
   t = 0..N−1, so h is injective on Z_N.
3. **Swap at the maximum.** Take x = argmax h. Then h(x) > h(x±ℓ) for ℓ ≢ 0, so P_x(ℓ) > 0,
   hence ≥ 1. Since h rises into x and falls after it, W_{x−1} = 1 and W_x = 0: the bond is a
   "10".
4. **Strictness.** W is balanced ⟺ max h − min h < 1. If W is unbalanced, take y = argmin h
   and ℓ ≡ y − x. Then P_x(ℓ) = (h(x) − h(y)) + (h(x) − h(x−ℓ)) > 1, so P_x(ℓ) ≥ 2, and the
   length-ℓ window multiset strictly contracts. ∎

Check (`ex_h.c`): every unbalanced coprime necklace for N ≤ 24 (777,256 words) — the
argmax-h swap is a strict WM move, 0 exceptions. (Recorded for contrast, `ex_lyn.c`: the
Lyndon-rotation bond works only ~80–100% of the time; it is not the right choice.)

### THEOREM (crossing case, coprime counts) — proved
Let A, B ∈ SL₂(R) with tr A, tr B > 2 and μ < 4 (crossing). Fix letter counts (m, n) with
gcd(m, n) = 1. Then for every cyclic word W with m A's and n B's,

  tr W ≥ tr C_{m,n},

where C_{m,n} is the Christoffel word. More strongly, the q^j-weighted K_R laws are
convex-order minimal at C for every q ∈ (0,1] and r, and W ↦ tr W is monotone along
window majorization reached by adjacent WM swaps.

**Proof chain (all proved in these notes).**
1. Normal form for crossing pairs (cont. 5, Step A): simultaneously SPD, A = diag(λ, λ⁻¹).
2. Exact resummation (cont. 6): tr W ∝ Σ_R τ^{|R|} q^{j(R)} ρ^{K_R}, with q ∈ (0,1), τ > 0,
   ρ > 1. The prefactor depends only on (m, n).
3. Cut decomposition (cont. 10, Lemma 2): Σ_{|R|=r} q^{j}φ(K_R) ∝ Σ_c x^c H_c(φ).
4. Swap lemma (cont. 13): every adjacent WM swap weakly decreases every H_c(φ), φ convex.
   With φ = ρ^K, steps 2–3 give tr decreases.
5. Existence lemma (above): every unbalanced word with coprime counts has a *strict* adjacent
   WM swap.
6. Termination: strict WM moves strictly decrease Σ_ℓ Σ_windows c², so the chain ends at a
   balanced cyclic word. With coprime counts that is unique up to rotation: the Christoffel
   word. Each step weakly decreases tr. ∎

Caveat (honest): the theorem rests on these notes' own proofs. They have mechanical checks
(listed in each section) but no external review yet. Step 1's normal-form derivation and step 2's
resummation were verified symbolically and with exact rationals in earlier sessions.

### gcd(m, n) = d > 1 — still open
- Powers reduce: if W = U^d then tr W = P_d(tr U), with P_d increasing on [2, ∞) (Chebyshev,
  det 1, all traces > 2), and C_{m,n} = C′^d. So periodic words reduce to shorter ones.
- Primitive words with gcd > 1 can be **stuck**: 8 words for N ≤ 20 admit no single WM
  transfer at all (cont. 13). The theorem still holds for them numerically.
- New evidence (`ex_hg.c`): swapping at **all** maxima of h simultaneously is a strict WM
  move for every gcd>1 primitive unbalanced word, N ≤ 20 (≈ 42,000 words, 0 exceptions).
  Needed: a multi-swap version of the swap lemma — the reflection bijection with several
  centres (the maxima, all at equal height). Not done.

## Session 2026-12-10 (cont. 15): gcd > 1 by a limit argument — THEOREM for all counts

The multi-centre reflection route was not pursued: maximum sets of stuck words are irregular
(e.g. {0, 8, 12} ⊂ Z₁₆; `mx.py`), and reflections about different maxima do not commute.
Instead, the gcd > 1 case is derived from the coprime theorem.

**Setting.** A, B ∈ SL₂(R), tr > 2, crossing (μ < 4). Normal form (cont. 5): A = diag(λ, λ⁻¹),
B = [[p, r],[r, q]] with r > 0 (4 − μ = (λ−λ⁻¹)² r² > 0, so r ≠ 0; conjugate by diag(1,−1)
if needed). Every word containing both letters is then a positive matrix of det 1 with
trace > 2 (a, d > 0, ad = 1 + bc > 1 ⇒ a + d > 2), so tr = ρ + ρ⁻¹ with ρ = spectral radius > 1.

Let W have counts (m, n), d = gcd(m, n), m = dm′, n = dn′, P′ = m′ + n′, C′ = C_{m′,n′},
C = C_{m,n} = C′^d (as cyclic words).

**Step 1 (coprime counts).** For L ∈ nZ_{>0}, gcd(Lm+1, Ln) = 1: a prime dividing Ln and Lm+1
cannot divide L, so it divides n — but then it divides L. Hence, by the coprime theorem,
tr(W^L A) ≥ tr C_L, where C_L = C_{Lm+1, Ln}.

**Step 2 (left side).** W is a positive SL₂ matrix with distinct eigenvalues, so
tr(W^L A) ≤ κ_W ρ(W)^L. Thus limsup (1/L) log tr(W^L A) ≤ log ρ(W).

**Step 3 (structure lemma for C_L; proved).** Write C_L as the mechanical word
s_t = ⌊(t+1)β + c⌋ − ⌊tβ + c⌋ with β = (Lm+1)/N_L, N_L = L(m+n)+1. Let g(t) be the number of
A's in the window [t, t+P′). Since P′β = m′ + ε with 0 < ε < 1, g ∈ {m′, m′+1}, and
g(t) = m′+1 iff frac(tβ + c) ∈ [1 − ε, 1). As tβ runs over all multiples of 1/N_L, the number
of such t is ε N_L = P′(Lm+1) − m′(L(m+n)+1) = P′ − m′ = **n′**, independent of L. Since
s_{t+P′} − s_t = g(t+1) − g(t), the word is P′-periodic except at ≤ 2n′ positions. So C_L
splits into ≤ 2n′ segments, each a power X_j^{K_j} of a length-P′ block followed by a short
remainder Y_j (|Y_j| < P′). A long segment's block is a cyclic word with m′ A's whose powers
are balanced, hence a rotation of C′. Also Σ_j K_j = N_L/P′ − O(n′) = Ld + O(1).
(Checked: the count is exactly 2n′ for every (m,n), L tested; `gcd_lim.py`.)

**Step 4 (right side).** *(Corrected after review: the original text claimed every X_j is
conjugate to C′; that holds only for blocks with K_j ≥ 2.)* Fix K₀ such that
X^K ≥ ½ ρ′^K Π_X entrywise for every rotation X of C′ and every K ≥ K₀. Here ρ′ = ρ(C′), and
Π_X is the Perron projector, strictly positive because every block containing a B is a strictly
positive matrix (A positive diagonal, B > 0). Every segment with K_j ≥ K₀ is X_j^{K_j}·Y_j with
X_j a rotation of C′. All other material — short blocks, remainders, and all-A pieces A^k,
which are positive diagonal — is lumped into bounded products Z drawn from a finite set of
nonnegative invertible matrices. Every row and column of such a Z has a positive entry, so
vᵀZu > 0 for positive v, u, uniformly in L. At most 2n′ segments occur, and the K_j with
K_j < K₀ cost O(1) total length.
There are finitely many possible X_j and Y_j, and a bounded number of segments, so
tr C_L ≥ κ′ ρ′^{Σ K_j}. Hence liminf (1/L) log tr C_L ≥ d log ρ′ = log ρ(C).

**Step 5.** From steps 1–4: log ρ(W) ≥ log ρ(C), and tr = ρ + ρ⁻¹ is increasing on ρ > 1.
So **tr W ≥ tr C**. ∎

Numerical sanity (`gcd_lim.py`, W = 0011001100110101, three random crossing pairs, 60
digits): (1/L) log tr(W^L A) and (1/L) log tr C_L converge to log ρ(W) and log ρ(C), with
log ρ(W) > log ρ(C) throughout (e.g. 8.3465 vs 7.9552).

### THEOREM (crossing case, all letter counts) — proved
For A, B ∈ SL₂(R) with tr A, tr B > 2 and μ = tr²A + tr²B + tr²AB − trA·trB·trAB < 4,
and any letter counts (m, n), the Christoffel word minimizes tr W over all cyclic words with
m A's and n B's.

Ingredients:
- Coprime counts: cont. 14 (normal form, resummation, cut decomposition, swap lemma,
  existence lemma).
- gcd > 1: this section.

The stronger statements are proved for coprime counts only (for gcd > 1, only the trace
inequality is proved here):
- the q^j-weighted K_R laws are convex-order minimal at C;
- tr is monotone along chains of adjacent WM swaps.

**Status / caveats.** This closes the cone-torus range 0 ≤ μ < 4 left open at the top of
these notes (μ < 0 was already covered; it is also covered by this proof). Everything rests on
this session's own arguments plus mechanical checks; no external review yet. The weakest links
to re-read are the cut-decomposition bookkeeping (Lemma 2) and the border cases of the
reflection bijection (both checked mechanically: `wm_bij.py`, `wm_Hc.py`).

## Adversarial review (2026-12-10)

Two independent reviewers were each given the claim and these notes, told to assume the
proof may be wrong, and asked to build their own checks rather than rerun the scripts here.

**Reviewer 1 — normal form, resummation, cut decomposition, swap lemma: all SOUND.**
- Re-derived the resummation independently: transfer matrix over σ ∈ {±}ⁿ, with
  #(+−) = j and #(++) = |R| − j. Checked exactly with rationals on 400 cases.
- Re-implemented Φ and enumerated all 14,757 R-configurations for n = 2..10: 0 violations.
- Brute-forced the swap lemma's conclusion: 812,868 H_c checks, 0 violations. The hypothesis
  is tight: all 3,828 moves violating D_r ≥ 1 break some H_c.
- Wording fix: Step A item 2 said "equals" where it should say "diagonally conjugate"
  (applied above).
- Also noted: the chain only needs "word form ⇒ run form" of Prop. B, which has a direct
  proof. Take the right window of r full runs (length ℓ = r + K_right); P(ℓ) ≥ 1 forces the
  left window of length ℓ inside r runs, so K_left ≥ K_right + 1.

**Reviewer 2 — Props A/B, existence lemma, gcd > 1 limit, coverage: all SOUND, two gaps fixed.**
- Gap: Step 4 of cont. 15 wrongly called every block a rotation of C′ — fixed above.
- Gap: the letter convention 1 = A was unstated — fixed above.
- Brute force (own code):
  - argmax-h swap strict WM: 1,338/1,338 coprime necklaces;
  - C_L structure: m, n ≤ 8, L ≤ 12n, 0 failures;
  - three forms of the WM condition agree: 8,286/8,286.

**Direct attacks on the theorem** (90- and 80-digit arithmetic, random SL₂ conjugation, λ from
1+10⁻⁸ to 10⁴, r from 10⁻⁸ (μ → 4) to 10⁵ (μ → −∞), gcd > 1 included):
279,396 + 5,573 comparisons, **0 violations**.

Verdict: no logical errors found; all gaps were presentational and have been patched. Still
pending: review by a human expert and a literature check (the result may be known in some form,
e.g. in work on cone tori / Bowditch conditions or ergodic optimization).

## Literature check (2026-12-10; two independent searches, network-limited)

**Verdict: PARTIALLY KNOWN — the crossing-case minimization for 0 ≤ μ < 4 was not found
anywhere, nor were the method's ingredients (Ising-ring resummation, window majorization ⇒
convex order, height-function swap).** No contradictions found.

Closest prior work (each reviewer verified these from text or abstract unless noted):
- **Lagisquet, Pelantová, Tavenas, Vuillon**, *On the Markov numbers: fixed numerator,
  denominator, and sum conjectures*, Adv. Appl. Math. (2021), [arXiv:2010.10335](https://arxiv.org/abs/2010.10335).
  - Prop. 21: for the Cohn pair A = [[1,1],[1,2]], B = [[2,1],[1,1]] (SPD, μ = 0 exactly), the
    top-right entry of a linear word is minimized by the Christoffel word.
  - The proof uses local ab↔ba "flattening/lifting" flips, close in spirit to our swap lemma.
  - It covers one pair, an entry rather than the trace, and linear words. For gcd ≥ 2 it has
    extra non-Christoffel minimizers. **Our theorem claims minimality, not uniqueness — state
    this explicitly.**
- **Jørgensen & Smith**, Duke Math. J. 61 (1990) 1–10 (text not accessed): co-parallel pairs —
  balanced words **maximize** the trace (the mirror statement).
- **Laskawiec**, LAA (2025), [arXiv:2406.16680](https://arxiv.org/abs/2406.16680): crossing ⇔
  det(AB−BA) > 0 (Thm 4.1). Spectrum-maximizing products of crossing pairs are A or B
  (Thm 1.10a). Says nothing about minimizers.
- **Gao**, *Lyapunov maximizing measures for balanced pairs of matrices*,
  [arXiv:2512.07340](https://arxiv.org/abs/2512.07340) (2025): iff-version of the
  co-parallel maximization (Thm 3.2). Crossing pairs are explicitly excluded.
- **McShane–Rivin** (1995), simple curves on hyperbolic tori / homology norm: gives μ ≤ 0
  geometrically (shortest curve in a primitive class is simple). Already noted at the top of these notes.
- **Ando–Hiai–Okubo** (2000); **Carlen–Lieb**, [arXiv:2203.06136](https://arxiv.org/abs/2203.06136):
  trace inequalities for products of two PSD matrices — real exponents, not word-by-word.
- **Hägele**, refined BMV bound, [arXiv:2611.00129](https://arxiv.org/abs/2611.00129):
  evenly-spread word bounds the *average* over words from below — the nearest matrix-analysis
  "balanced minimizes" statement, but only on average.
- **Jenkinson**, *Balanced words and majorization* (preprint; abstract only), Vesti
  [arXiv:1501.00871](https://arxiv.org/abs/1501.00871): balanced words are majorization-minimal
  for orbit/partial-sum orders. This is the combinatorial cousin of window majorization, but a
  different order.
- **Tan–Wong–Zhang**, McShane identity for cone surfaces, [arXiv:math/0404226](https://arxiv.org/abs/math/0404226);
  **Palesi**, trace systoles, [arXiv:2201.09088](https://arxiv.org/abs/2201.09088): cone-torus
  framework; no trace-minimization statement.
- Statistical physics (Hubbard 1978, generalized Wigner lattices) and scheduling
  (Altman–Gaujal–Hordijk 2000): balanced configurations minimize convex costs at zero
  temperature. No finite-temperature Ising-ring version was found.

Not accessed (blocked or unavailable): Jørgensen–Smith full text; Jenkinson's PDF; Parlier's
notes; Bombieri (2007).

Positioning for a write-up:
- New: the range 0 < μ < 4 (cone tori, non-discrete), uniformly for all crossing pairs.
- New: the method — exact Ising resummation, cut decomposition, reflection-bijection swap lemma,
  height-function existence, and the gcd > 1 limit.
- New corollary: balanced periodic products minimize the spectral radius at fixed frequency
  for crossing pairs, filling the gap left by Laskawiec/Gao, who treat maximization only.
- Recovered: μ ≤ 0 (geometric) and an analogue of LPTV's μ = 0 entry result.
- Note: in normal form every word is a positive det-1 matrix with trace > 2. So the
  elliptic-element issue raised for cone tori doesn't arise for the trace statement, although the
  "length" interpretation needs care in 0 < μ < 4.

## Geometry (2026-12-10): positive words vs all curves; the threshold μ = 2

The theorem is about the **positive semigroup**: words in A, B only. Geometric length statements
(shortest curve in a homology class, stable norm) need **all** cyclically reduced words with
exponent sums (m, n), inverses included. Test (`poc/ordering/geo/`): all cyclically reduced
words of length ≤ 9 (29,540), |tr W| against tr C_{m,n} for every class with m, n ≥ 1, at random
crossing pairs with prescribed μ.

| μ | violations of "C minimizes \|tr\| over all words in the class" |
|---|---|
| −1, −0.1, −0.001, 0, 0.001, 0.05, 0.3, 1, 1.9, 1.99, 2.0 | **0** / 139,150 each |
| 2.01 | 6,488 (min ratio 0.953) |
| 2.05, 2.2, 2.5, 3.0, 3.5 | 6,822 … 26,056 (ratios down to ≈ 0) |

**Sharp threshold μ = 2**, i.e. tr[A,B] = 0, which is cone angle θ = π via tr[A,B] = μ − 2 = −2cos(θ/2).
This is the same angle at which the cone-surface McShane identity of Tan–Wong–Zhang stops applying.

**Mechanism (proved, symbolic; `geo/sym.py`).** The shortest violators are the Christoffel word
with the commutator K = A⁻¹B⁻¹AB inserted. Exactly:
- tr(A⁻¹B⁻¹AB·AB) = (μ − 3)·tr(AB),
- tr(A⁻¹B⁻¹AB·AAB) and tr(A⁻¹B⁻¹AB·ABB) likewise equal (μ − 3)·tr of the Christoffel word
  (for these the identity is "trace difference = (μ − 4)·tr C").

So |tr(K·C)| < tr C ⟺ |μ − 3| < 1 ⟺ 2 < μ < 4. For longer C the ratio depends on the insertion
point, but its minimum tracks μ − 3 (`geo/kc.py`).

**Picture.**
- μ < 0 (hyperbolic one-holed torus): C minimizes over all curves in the class. This is
  classical (simple geodesic is shortest; McShane–Rivin).
- 0 ≤ μ ≤ 2 (cusp up to cone angle π): numerically C still minimizes over **all** words.
  **Conjecture G:** this holds, which would give a stable-norm statement for cone tori with angle
  ≤ π, including the non-discrete ones.
- 2 < μ < 4 (cone angle in (π, 2π)): fails for general words (commutator insertion), but C
  still minimizes over **positive** words — that is the theorem, and it is the right statement
  there.

## μ ≤ 2 all-words conjecture (Conjecture G): fails as written (exploratory, post-hoc)

Claim tested: for crossing pairs with μ ≤ 2, the Christoffel word C of class (m,n) minimizes
|tr| over all cyclically reduced words in A, B, A⁻¹, B⁻¹ with exponent sums (m,n).
The earlier "0 violations for μ ≤ 2" came from words of length ≤ 9 and classes with m,n ≥ 1 only.

Scripts: `poc/ordering/geo/claimP.c` (classes (1,0), (2,0)), `claimP2.c` (args
`lo hi maxlen trials minab`; random pairs at fixed μ via r = √(4−μ)/(λ−1/λ)), `kpow.py`.

| test | result |
|---|---|
| classes (1,0),(2,0), μ ∈ [0,1.5] | 162 violations; worst ratio 0.058 below, word AbaaBAbaB |
| same, μ ∈ [1.5,2] | 1,244 violations |
| same, μ < 0 | 0 |
| m,n ≥ 1, length ≤ 12, μ ∈ [0,0.5] | 0 |
| m,n ≥ 1, length ≤ 12, μ ∈ [0.5,1.5] | 832; worst 0.037, BAbaabbaBAba, class (2,2) |
| m,n ≥ 1, length ≤ 12, μ ∈ [1.5,2] | 7,146 |
| exact μ = 1.95, length ≤ 12 | 11,572 |
| exact μ = 0.98 / 0.6, length ≤ 13 | 312 each (class (1,0)) |
| exact μ = 2, 1, 0.5858, 0.381966, 0.267949 (cone angle 2π/k, k=2..6) | 0 (lengths 12–13) |
| exact μ = 0.3 | 0 at length 13 (presumably fails at longer lengths; not tested) |

So the conjecture is **false as stated**.

### Mechanism (proved): commutator powers

Let K = A⁻¹B⁻¹AB, κ = tr K = μ − 2 = −2cos(θ/2), where θ is the cone angle, and set δ = θ/4.
Then for every integer j,

  |tr(K^j·AB)| / tr(AB) = |sin((2j+1)δ)| / sin δ.

Proof sketch: K is elliptic with rotation angle θ/2 at the cone point. In the eigenbasis of K,
AB has a fixed relation to K (from tr(K·AB) = (μ−3)tr(AB), proved earlier). The sequence
t_j = tr(K^j AB) satisfies t_{j+1} = κ t_j − t_{j−1}, with t_0 = tr AB and t_{−1} = tr(K⁻¹AB) = tr AB (checked numerically). The signs alternate as (−1)^j, so the formula is stated for |t_j|.
So t_j = tr AB · sin((2j+1)δ')/sin δ' with 2cos(2δ') = κ. Checked numerically: max error 1.2e−47 over
40 random pairs, j = −6..6 (`kpow.py`).

Consequences:
- If θ/(2π) is irrational (generic μ ∈ (0,2)), (2j+1)δ comes arbitrarily close to πℤ. So the ratio
  gets arbitrarily close to 0 within class (1,1), and every class is violated at long enough length.
  This is a proof that the all-words conjecture fails for a dense set of μ ∈ (0,2). It fails for
  every μ ∈ (0,2) except where the ratio stays ≥ 1.
- If θ = 2π/k, then δ = π/(2k) and min_j |sin((2j+1)δ)|/sin δ = 1: no violation from this
  family (checked k = 2..7).
- Generic irrational-angle failures also show up at short lengths through other words (class (1,0) above).

### Corrected conjecture

For crossing pairs, C_{m,n} minimizes |tr| over all cyclically reduced words of class (m,n)
**iff the representation is discrete**, which we expect (unverified) means μ ≤ 0 (complete or funnel ends), or μ = 2 − 2cos(π/k)
(cone angle 2π/k, an orbifold).

Status:
- The "only if" direction is proved for irrational θ/2π (commutator powers). For rational
  non-orbifold angles 2πp/k with p > 1, it is not settled; the commutator family gives ratio
  sin(π/2k)·…, which can still be < 1. Not checked.
- The "if" direction is open. Expected argument (standard, not written out): in a hyperbolic torus or
  orbifold, a closed geodesic in a nonzero homology class can be shortened by cut-and-paste at
  self-intersections down to a simple one; simple curves in a class are parallel, i.e. the
  primitive Christoffel word (or its power). Elliptics cannot appear in nonzero classes. The cone
  point needs care: cut-and-paste can pass through it, and that is exactly where the
  non-discrete case breaks.
- An automorphism reduction (Christoffel word primitive ⇒ map class (m,n) to (d,0)) is only valid
  for the specific pair ρ∘ψ; the inverse automorphism need not keep traces positive. So it does not
  reduce the general claim.

Unaffected: the positive-word theorem holds for all crossing pairs (0 < … μ < 4), proved above. That is
the uniform statement.

## Discrete case: proved (all-words minimality ⇔ orbifold or μ ≤ 0)

**Theorem.** Let (A,B) be a crossing pair with μ ≤ 0 or μ = 2 − 2cos(π/k), k ≥ 2. Then every
w ∈ F(a,b) of class (m,n) (m,n ≥ 0, not both 0) has |tr w(A,B)| ≥ tr C_{m,n}.

**Corollary (iff).** For a crossing pair, all-words minimality holds in every class iff μ ≤ 0 or
μ = 2 − 2cos(π/k). Equivalently, the cone torus is an orbifold (cone angle 2π/k), or the pair is
a Fuchsian one-holed or punctured torus. The full write-up is in paper/ordering.tex (Theorem
"discrete", Lemma "quad", Corollary "iff").

### Lemma (new, proved): every crossing pair with 0<μ<4 is a cone-torus holonomy

- Let O be the crossing point of the axes. Write A = H_X H_O and B = H_O H_Y (half-turns), so that
  K = E² with E = H_O H_X H_Y.
- Let P = Fix(E) = Fix(K). Then AP = H_Y P and ABP = H_O P.
- Q = (P, AP, ABP, BP) has both diagonals with midpoint O, and they are not collinear (that would
  force the axes to coincide). So Q is a convex, nondegenerate quadrilateral.
- The side pairings A: [P,BP]→[AP,ABP] and B: [P,AP]→[BP,ABP] reverse orientation. The
  four vertices form one cycle.
- The angle sum α is in {θ, 2π−θ}. By continuity, α − θ is constant on each of {μ<2} and {μ>2},
  and one evaluation in each gives α = θ.
- Numerics (`geo/quad.py`): Q is convex for all 2×10⁴ random pairs. |α−θ| < 1e−7 except in 14
  floating-point-degenerate cases (λ < 1.003, max error 1.1e−4).

### Proof of the theorem (cut-and-paste)

1. **Structure.**
   - μ ≤ 0: the pair is a Fuchsian one-holed or punctured torus (cited: Goldman 2003).
   - Orbifold μ: the lemma gives a closed cone torus of angle 2π/k. That is an orbifold, so
     Γ is discrete, S = H²/Γ, and ker ρ = ⟨⟨[a,b]^k⟩⟩.
   - Classes h ≠ 0 are hyperbolic: torsion in a one-relator group is conjugate into the
     relator's root (Karrass–Magnus–Solitar), and parabolics only occur for μ = 0, as powers of K.
2. **Lower bound (no discreteness needed).** Any curve c in S° = S∖{cone point} freely homotopic to
   v has ℓ(c) ≥ τ(ρ(v)). Proof: develop it.
3. **Realization (the only use of discreteness).** H² minus the elliptic fixed points covers S°
   with deck group Γ. Perturb the axis segment [y, ρ(w)y] off those points. Its projection is a
   curve c ⊂ S° of length ≤ τ(ρ(w)) + ε, with ρ(w') = ρ(w). Since ker ρ ⊆ ⟨⟨[a,b]⟩⟩, w' has the
   same class.
4. **Cut and paste.** Resolve the double points of c, preserving orientation. This gives
   disjoint simple curves.
   - Inessential and peripheral components have class 0.
   - Disjoint nonseparating curves are isotopic, so at least d components have class h₀ (where
     (m,n) = d·h₀).
   - Each of these is conjugate to the Christoffel word C_{h₀} (Nielsen; Osborne–Zieschang), so
     its length is ≥ τ(C_{h₀}) by step 2.
   - Total: τ(w) ≥ d·τ(C_{h₀}) = τ(C_{m,n}).

Non-discrete cone tori break exactly step 3: τ(ρ(K^j AB)) is not realized by a curve in S°.

### Converse (proved)

The commutator formula |tr(K^jAB)|/tr AB = |sin((2j+1)δ)|/sin δ, with δ = θ/4, gives violations
in every non-orbifold case:
- θ/2π irrational: (2j+1)δ mod π is dense, so the ratio can be pushed below 1.
- θ/2π = p/q in lowest terms with p > 1, p odd: choose (2j+1)p ≡ 1 mod 2q. The ratio is
  sin(π/2q)/sin(pπ/2q) < 1.
- p even: q is odd. Take 2j+1 = q; then the trace is exactly 0.

Checked with explicit matrices for all p/q with q ≤ 12 (`geo/rational.py`): min ratio ≥ 1 iff p = 1.

### Caveat and numerics

- We do **not** claim that ⟨A,B⟩ is non-discrete at angles 2πp/q with p > 1. K has finite order
  there, and exotic discrete groups are not excluded. The clean dichotomy is between orbifold and
  non-orbifold cone angle.
- Exhaustive all-words checks: 0 violations at k = 7 (length ≤ 15, 1.3×10⁷ words) and for
  μ ∈ [−1.5, 0) (length ≤ 13).
- At μ = 0.3 (non-orbifold) there are also 0 violations up to length 15. That is consistent: the
  first commutator violation there is K⁵AB, which has length 22.

## Paper hardening (step 1 of "1 then 2")

### Independent adversarial review of the final section

The reviewer ran its own checks at 60 digits.

Nothing came back WRONG. Three gaps were found, all now fixed:
- **Lemma quad:** X and Y were not pinned down. They are now the midpoints of [O, AO] and [O, B⁻¹O]. Added the SL₂ sign remark: K = −E² there, so (tr E)² = 4 − μ.
- **Lemma quad:** the "single evaluation" was not exhibited. At λ=2, p=1 we now give μ=1 ⇒ α=θ=2π/3 and μ=3 ⇒ α=θ=4π/3. The reviewer's own check found |α−θ| < 1e−50 for 3000 random pairs at 60 digits. The earlier "14 outliers" were float64 artefacts.
- **Step 2:** the wording now uses the quotient covering, with ρ(w′) = ρ(w) up to conjugacy.

Other reviewer checks:
- Confirmed: the commutator formula, the corollary's number theory (also every p/q with q < 40), and the Goldman component.
- Confirmed: x, y > 2 forces z > 2, which puts the pair in the Fuchsian component.
- The 50-digit word check found 0 violations at k = 3, 4 and μ = −0.5, 0, for length ≤ 9.
- In double precision the reviewer saw spurious violations at a 1e−8 relative error. The paper's runs use a 1e−10 tolerance, and spurious errors can only add violations. Recorded in the paper.

### Literature check

- **Cone-torus quadrilateral (P, AP, ABP, BP): KNOWN.** Goldman 2003, Thm 3.4.1 and Lemma 3.4.2 ([arXiv:math/0305096](https://arxiv.org/abs/math/0305096)). The paper now cites it and presents the half-turn proof as a self-contained alternative.
- **"If" direction for μ ≤ 0: KNOWN.** McShane–Rivin ([arXiv:math/0005220](https://arxiv.org/abs/math/0005220)); see also Massart–Parlier ([arXiv:1406.5432](https://arxiv.org/abs/1406.5432)).
- **Not found anywhere:**
  - the positive-word theorem for general crossing pairs;
  - the orbifold "if" direction;
  - the converse (K^jAB violations);
  - the Sturmian Lyapunov-*minimizing* measure.
- **Closest neighbours:** LPTV Prop. 21 (a matrix entry, for the Cohn pair only), and Gao [arXiv:2512.07340](https://arxiv.org/abs/2512.07340). Gao covers maximizing for balanced pairs, which have nested (non-crossing) axes.
- **Open lead:** discreteness at rational angles p > 1. Purzitsky–Rosenberger (Math. Z. 1972, with a 1973 correction) and Gilman's Memoir (AMS 561) were not accessible here.

### μ ≤ 0 structure: now proved in the paper (Lemma trunc)

- Same half-turn setup, now with P the pole of axis(K), which is hyperideal.
- The side lines pass through the half-turn points. Adjacent and opposite polars share a common perpendicular, so they are ultraparallel.
- The convex right-angled octagon property is open, and closed in {μ<0}: each way it could degenerate forces collinearity or shared axes. The region is connected.
- μ=0: a convex ideal quadrilateral with parabolic vertex cycle.
- Numerics (`geo/trunc2.py`): 20000 random pairs in double precision. 63 failures, all with λ < 1.015, and every one passes at 60 digits (`geo/trunc_mp.py`). A further 400 random pairs at 60 digits: all ok.
- Abstract and intro were corrected; they had still advertised the false μ ≤ 2 threshold.

## Ergodic version (step 2): Sturmian measures minimize the Lyapunov exponent

**Theorem (paper Thm "erg").** Let (A,B) be a crossing pair and ν any shift-invariant
probability on {A,B}^ℤ with A-frequency α. Then χ(ν) ≥ χ(S_α), where S_α is the Sturmian
measure. Hence L(α) = χ(S_α) is the constrained minimum, and L is convex and continuous.

Proof ingredients:
1. **Uniform hyperbolicity.**
   - On ℝP¹ the fixed points sit in the cyclic order e₁(att A) < v₊(att B) < e₂(rep A) < v₋(rep B).
   - So the arc from just after v₋, through 0, to just before π/2 is mapped strictly inside itself by both A and B. Birkhoff contraction then gives a continuous unstable direction.
   - So χ(ν) = ∫φ dν with φ continuous, and χ is affine and weak*-continuous.
   - Note: crossing axes interlace on ∂H², but the attractors are still adjacent. That is what makes the cone exist.
2. **Continuity of S_α.** There is a unique invariant measure on balanced sequences of slope α (Morse–Hedlund; skew Sturmian sequences are not recurrent). The set of balanced sequences is closed, so S_α is continuous in α.
3. **Approximation.** Periodic measures are dense (Parthasarathy). The main theorem applies to each periodic approximant, then pass to the limit.
4. **Convexity.** χ and f are both affine.

Open: uniqueness of the minimizer.

Numerics (`poc/ordering/erg/`), 12 random crossing pairs:
- Bernoulli and Markov measures at frequencies 0.2–0.71 never fall below L beyond Monte-Carlo error.
- An initial −0.009 "violation" was noise: re-estimated as −0.0014 ± 0.0024 at λ = 1.08, where B dominates.
- L is convex on a 49-point grid. The second differences reach ~0 somewhere, so L is locally flat there (not yet explained).

### Second adversarial review (Lemma trunc, ergodic section): fixes applied

- **Lemma sturm, GAP (real).** "Balanced with f = α" was ambiguous. The measure ½δ_{A^∞} + ½δ_{B^∞} is carried by balanced sequences and has f = ½, so uniqueness fails without the slope condition.
  - Fixed by defining 𝓑_α through the closed condition |#_A(window of length n) − nα| ≤ 1.
  - This condition passes to weak* limits, which repairs the continuity proof.
- **Lemma trunc, minor gaps.**
  - Added: the side pairings reverse the boundary orientation, so the octagon and its image lie on opposite sides of the paired edge.
  - Added: a citation for Poincaré's theorem with free sides (Ratcliffe §11.2).
- **Lemma uh.**
  - Wording: the attractors must be in the *interior* of the arc.
  - The cyclic order needs only B symmetric and positive.
  - Cited Avila–Bochi–Yoccoz for the cone estimate.
- **Checked SOUND:**
  - the open–closed argument and the example λ=2, p=1, μ=−1. 5000 random pairs: 3 double-precision failures, all of which pass at 60 digits;
  - index conventions for u(x);
  - the Morse–Hedlund step;
  - the periodic-density step;
  - convexity.
- **Reviewer numerics, 8 pairs with μ ∈ [−4.4, 3.9]:**
  - Markov chains: minimum χ − L(actual frequency) = +9e−6.
  - Perturbed Christoffel words: never below L.
  - Bernoulli: an apparent −0.009 came from evaluating L at the nominal α instead of the sample's actual frequency. Corrected, it is +9.0e−4 ± 0.3e−4.

## Uniqueness and a second proof (exploratory work, then proved)

- **L strictly convex (proved).**
  - Take Farey-neighbour Christoffel words X, Y; then XY is a basis completion, so x²+y²+z²−xyz = μ.
  - With s = ρ(X)ρ(Y) + 1/(ρ(X)ρ(Y)), we get s² − xys + x² + y² − μ = 4 − μ > 0 and s > xy/2.
  - So tr XY < s, i.e. ρ(XY) < ρ(X)ρ(Y). The defect is tiny, which is why L looked nearly piecewise linear.
  - Checked at 40 digits (`erg/strict.py`).
- **Local inequality (★) (proved by computer algebra, `erg/star_sym2.py`).**
  - Statement: tr(P·BA·Q·BA)·tr(P·AB·Q·AB) < tr(P·AB·Q·BA)·tr(P·BA·Q·AB).
  - RHS − LHS = (4−μ)·Π/(λ²p²p₂₂²q₂₂²), where Π has 61 monomials, all with positive coefficients, each containing det P or det Q.
  - Strict: the restriction to diagonal P, Q is a nonzero positive sum.
- **Strict submodularity of log tr on height functions (proved).** Diamonds are exactly (★); the standard induction on finite distributive lattices does the rest.
  - Numerics: 100k random tests including translates, 0 violations (`erg/submod*.py`).
  - Note: tr itself is NOT submodular (4/3000 violations). log tr is.
- **Uniqueness theorem (proved).** tr W > tr C_{m,n} unless W is a rotation of C_{m,n}, for **all** (m,n), including gcd > 1.
  - Argument (Aubry crossing): a non-balanced minimizer crosses one of its own translates, which contradicts strict submodularity.
  - This is a second proof of the main theorem that bypasses the Ising, swap and existence lemmas and the gcd limit argument.
  - Float64 showed 25 "ties". At 60 digits there are 0 ties in 1589 classes; the minimum relative gap is 5e−34, so the gaps are genuinely tiny (`erg/uniq_mp.py`).
- **Still open:** uniqueness among all invariant measures. The route is an infinite-volume Aubry–Mather argument.

## Stage 0: non-crossing pairs μ > 4 (exploratory)

Normal form: A = diag(λ, 1/λ), B = [[p, s], [−s, q]]. Co-parallel means tr AB > tr A·tr B/2.
Scripts are in `poc/ordering/noncrossing/`. Words with N ≤ 12; classes with m or n = 1 are
excluded.

| | min of ρ | max of ρ | (★) direction | Farey |
|---|---|---|---|---|
| crossing (control) | balanced | clustered or balanced | submodular (proved) | submult |
| co-parallel | **clustered A^mB^n**, 2755/2755 | **balanced**, 2755/2755 (= Jørgensen–Smith) | **supermodular**, 3508/3508 nondegenerate | supermult, 1381/1381 |
| anti-parallel | elliptic words in 562 classes; else mostly clustered, 272 "other" (clustered plus a defect) | mostly balanced | mixed; 713 tests had nonpositive traces | mixed |

**Verdict.** GO for co-parallel:
- The submodularity method reverses there and would give a new proof of Jørgensen–Smith with uniqueness.
- "Clustered minimizes" is a clean new-looking conjecture; literature not yet checked.
- It connects to Sturmian Schrödinger operators: same-side hyperbolic energies give co-parallel pairs with μ = 4 + V².

NO-GO for anti-parallel as a clean theorem: elliptic products appear, and there is no pattern.

## Third review (submodularity / uniqueness section): SOUND, minor fixes applied

- The reviewer re-ran the certificate. It has 61 terms, no negative coefficients, and every term contains dP or dQ.
- They confirmed the identity r²(λ²−1)² = (4−μ)λ² and that p² divides the raw numerator.
- They confirmed that p₂₂, q₂₂ > 0 for words.
- Covers / induction / modularity were proved independently; uniqueness was checked exhaustively at 60 digits; the Farey identity reduces to s² − xys + x² + y² = 4.
- Fixes applied:
  - off-by-one labelling of the raise;
  - the symbol m is no longer reused for the meet;
  - the lemma statement now says "crossing pair";
  - the defect asymptotic is stated as holding only for large traces;
  - the origin of the denominator is now spelled out.

## Co-parallel pairs: clustered words minimize (PROVED; paper Thm "cop")

**Normal form.** Use the cone [att_B, rep_A]. Then A = [[λ,0],[u,1/λ]] and B = [[κ,w],[0,1/κ]], with λ, κ > 1 and u, w > 0. Every such pair is co-parallel: μ − 4 = uw·(positive).

**Expansion.** tr W = Σ_j (uw)^j S_j(W), where S_j sums over alternating choices b < a < b < a … of positions.
- S_0 is the same for every word.
- For j ≥ 2, S_j(A^mB^n) = 0, since an alternating choice needs two A-runs.
- S_1 = λ^{m−1}κ^{n−1} Σ_{(b,a)} λ^{−2α} κ^{−2β}.

**Key lemma.** N(i,j) := #{(b,a): α ≥ i, β ≥ j} ≥ (m−i)(n−j).
- Write N(i,j) = Σ_b (m − max(i, g_b)), where g_b is a sum of j consecutive A-gaps.
- (g_b) is majorized by the clustered vector, and m − max(i, ·) is concave, so Karamata gives the bound.
- Abel summation finishes the proof.

**Checks.**
- The lemma held in 68,688 cases (N ≤ 14).
- The S_1 formula matches the exact w-coefficient.
- Coefficientwise domination held in 784/784 cases.

**Failed route (recorded).** A co-parallel analogue of the local inequality (★):
- It holds for words (20k/20k).
- It is FALSE for general nonnegative P, Q in the triangular form (4919/20000 fail).
- It is also false for matrices preserving both extreme invariant cones (149/756 fail).
- There is no certificate in any of the 4 natural cone coordinates (mixed signs).
- The μ = 4 surface does not divide the difference.
- So a submodularity proof of Jørgensen–Smith needs more of the semigroup structure. Open.

## Measure-level uniqueness (PROVED; paper Thm "muniq")

**Statement.** For a crossing pair, if an invariant measure ν has χ(ν) = L(f(ν)), then ν = S_{f(ν)}. So the Sturmian measure is the *unique* Lyapunov minimizer at each letter frequency. This was listed as open in the previous round.

**Key new input: the rank-one limit of (★) has a closed form.**
- For P = u vᵀ, tr(P X Q Y) = vᵀ X Q Y u is bilinear in (X, Y). Cauchy–Binet gives:
  RHS − LHS = det Q · det[BAu, ABu] · det[(AB)ᵀv, (BA)ᵀv].
- In the normal form, both determinants equal −r(λ²−1)/(λ²p) · Φ, where Φ(w) = λ²p²w₁² + (λ²+1)pr·w₁w₂ + (1+r²)w₂².
- So the gain is (4−μ)·det Q·Φ(u)Φ(v)/(λp)². This is > 0 for nonzero u, v ≥ 0, for every crossing pair.
- For μ ≤ 0, Φ is indefinite on R² (K is hyperbolic), but it stays positive on the positive quadrant.
- Check: `poc/ordering/erg/rank1_cb.py` (sympy factorization; 20k random checks, relative error 2e−15).
- Consequence (Lemma "gain"), by compactness of normalized words plus their rank-one limits: for a finite set of short words Q, the diamond gain is ≥ g0 > 0 uniformly in the long arc P.

**Proof outline.**
1. Reduce to ergodic ν, by Jensen and strict convexity of L (the Farey-mediant computation, now Lemma "strict").
2. A non-Sturmian ergodic ν has a typical point that is not balanced. This gives a defect pattern Z, with ν[Z] > 0, containing two windows of length k with A-counts c−1 and c+1.
3. Take a generic segment W_N and its crossing translate h' = h(·+k) − c. Double-telescope over maximal chains: 2F(h) − F(h∧h') − F(h∨h') = Σ D_{s,t}, a sum of diamond gains, each > 0.
4. Each occurrence of Z contributes a diamond whose short arc has length < |Z|, so it contributes ≥ g0. This gives gain ≥ g0·ν[Z]·N/2.
5. Hence χ(ν) ≥ L(α) + g0·ν[Z]/4. No sub-action is needed: the gain is linear in N, while the errors are O(1).

**Earlier plan, abandoned (recorded).** I first planned to go through a Bousch / Contreras–Lopes–Thieullen sub-action, closing at recurrence times to get periodic words with excess → 0. The linear-in-N gain makes this unnecessary.

**Numerics.** `poc/ordering/erg/muniq_gain.py`: for Bernoulli(0.4) segments, the crossing gain G_N grows linearly in N (G_N/N ≈ 0.02, 0.003 and 0.0006 for three pairs, N = 200–1600).

**Fourth adversarial review (independent agent).** It found no fatal error and no substantive gap. It re-derived the Cauchy–Binet identity and the strict-convexity algebra, and checked the telescoping, the defect pattern and the limits. Seven presentation points, all fixed in the paper:
- (BA)⁻¹AB is *conjugate* to K, not equal to it;
- why a balanced sequence of frequency α lies in B_α;
- occurrences of Z use fixed offsets, so distinct occurrences give distinct cells and there is no wrap-around;
- the chain indices are unique, and the arc letters are those of z_{s−1,t−1}, not of W_N;
- the bounded-norm subsequence is eventually constant;
- citations for the Christoffel tree and the Fricke identity;
- M_N reads the word backwards (harmless, because A and B are symmetric).

**Caveat.** g0 can be astronomically small: at 400 digits, ~1e−31 for Q = B³ at μ ≈ −1.4e6, and ~1e−19 as μ → 4⁻ (`poc/ordering/erg/gain_hp.py`). This does not affect the proof.

## Lower spectral radius: a complete devil's staircase (PROVED; paper §"lsr", Thm "lsr")

**Setup.** For a crossing pair, log ρ̌{A, tB} = min_α [L(α) + (1−α) log t]. The minimizer α*(t) is unique by strict convexity. Lower finiteness holds iff α*(t) is rational (by Thm main, Thm uniq and Thm muniq).

**Closed-form plateaus (new).** The kink of L at p/q is q·log((z² − μ)/(z² − 4)), where z = tr C_{p/q}.
- It is positive iff μ < 4.
- Derivation: the Perron projector Π = (C − ρ⁻¹)/(ρ − ρ⁻¹) gives one-sided derivatives along C^kY and XC^k in the Christoffel tree. Then (xρ − y)(yρ − x) = ρ(z² − μ), by the Fricke identity.
- Endpoints: L'(0+) = log((tr AB − tr A/ρ_B)/(ρ_B² − 1)), and L'(1−) = log(λ/p).

**Complete locking (new).** The plateaus sum to the full range, so the failure set T_∞ is uncountable, Lebesgue-null and nowhere dense, and L' is a pure jump function.
- The interval remainder is R(I) = d·log(1 + ρ_Yε/(zρ_Y − x)) + b·log(1 + ρ_Xε/(zρ_X − y)), with ε = s − z = (4 − μ)/(z − s').
- If both parents are long, the bound is C·q·κ^{−2q}. If one parent is short, use one-sided continuity of the derivatives of a convex function.

**Failed shortcut (recorded).** "tr XY is the larger Fricke root" is FALSE for some Farey neighbours: 870/204000 at 60 digits, always with one parent short (`bigroot_mp.py`). So the remainder bound had to be split into those two cases.

**Example.** A = diag(2, 1/2), B = [[1,1],[1,2]], μ = 7/4.
- The unscaled pair is locked at α* = 3/5, attained by BABAA; brute force over all words of length ≤ 16 agrees.
- The golden slope occurs at t* = 0.4333670273993395880753…; brute force at t* picks the slope-5/13 Christoffel word.

**Numerics** (`poc/ordering/lsr/`):
- The identity range = plateaus + remainders holds to 1e−117 (`staircase.py`).
- The closed form matches the Perron-vector formula to 1e−117.
- The plateaus with q ≤ 40 fill all but 3e−14 of the range at μ = 3.24. They leave 2.3 unfilled at μ ≈ 4 − 2e−5, where traces grow slowly.

**Failed route (recorded).** Proving the kink sign by "Perron directions of the rotations are ordered like a circle rotation" is FALSE: 453/16800 cases fail (`order_test.py`). The Fricke computation made it unnecessary.

**Literature** (checked by agents: abstracts, partial HTML, and the extracted text of Breuillard–Sert §6):
- [Bochi–Morris](https://arxiv.org/abs/1309.0319): lower finiteness fails on a residual set, in the NON-dominated regime (hyperbolic + elliptic pairs). Crossing pairs are dominated, so they are outside this.
- [Jenkinson–Pollicott](https://arxiv.org/abs/1501.03419): the UPPER radius for co-parallel positive pairs. They give a staircase with nowhere-dense irrational set; we found no closed-form plateaus. Their §11 was not read.
- [Breuillard–Sert](https://arxiv.org/abs/1809.02404) §6.9: maximizing Sturmian pairs (disjoint axes, same direction), using JP. Lemma 6.8: lower finiteness length 1 for such pairs.
- Not found anywhere: the crossing/lower staircase, the closed-form plateau lengths, completeness.

**Corollary (new): dimension and genericity.**
- For each crossing pair, the failure set T_∞ has Hausdorff dimension 0. Reason: the covering sums over the depth-n remainder intervals vanish for every σ > 0.
- On the open set of scaled crossing pairs (sA, tB), lower finiteness holds on an open, dense, full-measure set.
- It fails on a set that is nonempty, nowhere dense and null. Openness comes from continuous closed-form plateau endpoints; the measure statement comes from Fubini.
- This is the lower-radius analogue of Maesumi's measure-zero conjecture, here in the crossing (dominated) region. Contrast: Bochi–Morris get residual failure in the non-dominated regime. Morris (arXiv 1510.00209), for rank-one/elliptic pairs, gets finiteness on full measure but failure on a residual set.

**Fifth adversarial review (independent agent).** It found no fatal problems; every formula re-derived. Its independent chord-slope check matched to 1e−30 on 15 randomly conjugated pairs, and it recomputed t* to 25 digits (`poc/ordering/lsr/review/`). Fixes applied:
- **Nowhere density:** now proved through the closed set F = range minus the open plateaus.
- **Continuity of α\* and "L′ is a pure jump function":** now argued.
- **Item 1:** restricted to p/q ∈ (0,1).
- **Reduction:** "inf = min" is made explicit, together with ρ̌ = inf ρ(W)^{1/|W|}.
- **Domination constants:** derived from the cone.
- **Notation clash:** L'(1−) is written in invariant form, avoiding the clash with p.
- **The 1e−117 agreement:** relabelled as a consistency check, not evidence.
- **Morris 1510.00209:** now cited.

**Correction to an earlier "applications" claim.** 1D Schrödinger transfer matrices T_v = [[E−v, −1],[1, 0]] with two values a, b have μ = 4 + (a−b)² ≥ 4 (sympy). They are NEVER crossing; in common gaps they are co-parallel. So the crossing theorem does not apply to diagonal-disorder Schrödinger operators. What applies is Thm cop: at fixed density the segregated arrangement minimizes ρ, while Jørgensen–Smith says the balanced one maximizes. Crossing pairs need a different model (e.g. hopping disorder); not checked.

## Higher dimension: Stage 0 (EXPLORATORY, post-hoc classes)

**Reformulation.** In 2×2, crossing pairs (μ < 4) are exactly the non-commuting pairs that can be conjugated together to positive definite matrices. Orthogonally diagonalize A; then B is symmetric PD, and conjugating by a sign makes r > 0. So the main theorem says: *for 2×2 PD A, B, Christoffel words minimize the trace.* Our matching (all-word) case of Araki–Lieb–Thirring is tr((AB)^n) ≤ tr(AⁿBⁿ).

**Does it extend to d ≥ 3?** Exhaustive search over cyclic words, N ≤ 11–14 (`poc/ordering/dim3/`):

| class (d = 3..5) | Christoffel minimizes tr | Christoffel minimizes ρ |
|---|---|---|
| general PD, moderate conditioning | 0 violations / 5780 | 0 / 2597 |
| general PD, ill-conditioned | **FALSE**: 7 classes (negative traces, e.g. tr = −4e12 vs +2e10) | **FALSE**: 3 classes |
| A positive diagonal, B PD with positive entries | 0 / 2597 + 0 / 2200 (ill-conditioned) | 0 / 2597 |
| A positive diagonal, B TP2 | 0 / 2200 | — |
| A, B both PD and entrywise positive | 0 / 3300 | — |
| A positive diagonal, B positive but NOT PD | fails in 5 / 12 pairs | — |

- The clustered word AᵐBⁿ was the maximizer in every general-PD case (0 / 5780). This is the Ando–Hiai–Okubo / Plevnik direction.
- **The local inequality (★) FAILS for d ≥ 3**: 4992 / 200k for general PD, and 127 / 3000 even in the positive class (all at d = 5). So the submodularity proof does not transfer. Words in ≥ 3×3 PD matrices can also have negative trace (32 / 200k).
- **Conjecture (d ≥ 3, open):** if A, B are PD and entrywise positive in a common basis, Christoffel words minimize the trace and the spectral radius. Failed: the version for all PD pairs (counterexamples above).

**Literature for the PD reformulation** (agents; abstracts + HTML):
- [Hillar–Johnson](https://arxiv.org/abs/math/0511411): an explicit 3×3 PD pair with tr(ABA²B²) < 0 < tr((AB)³). So "balanced minimizes tr" is known to be false for general PD pairs at d = 3, consistent with our ill-conditioned counterexamples. They also give a trace-positivity conjecture for words.
- [Carlen–Lieb](https://arxiv.org/abs/2203.06136): counterexamples to Ando–Hiai–Okubo in 3×3. They prove AHO (two-block, real exponents) for all s, t under the hypothesis "−log X has nonpositive off-diagonal entries in an eigenbasis of Y" (Thm 2.7). This is close in spirit to our positivity classes.
- [Furuichi–Kuriyama–Yanagi](https://arxiv.org/abs/1001.1384) Thm 2.2: for 2×2 PSD, equal spacing (real exponents) minimizes and clustering maximizes. They conjecture it for n×n (Conj 2.8), which is false by the above.
- AHO 2000: the 2×2 case and two-block words.
- **Not found anywhere:** the integer-word statement "Christoffel minimizes among all words with given counts", even for 2×2. So paper Cor "pd" (2×2 PD ⇒ Christoffel minimizes, uniquely unless AB = BA) appears new. It refines Araki–Lieb–Thirring at the word level.
- The higher-dimension conjecture is now stated for positivity classes only (see the table above).

## Higher dimension: looking for a proof mechanism (EXPLORATORY + partial results)

**What does NOT transfer from 2×2** (positive classes, d = 3–5, N ≤ 10; `mech.py`):

| ingredient | class a (A diag, B PD+pos) | class p (both PD+pos) | general PD |
|---|---|---|---|
| swap lemma (D_s ≥ 1 swaps lower tr) | FALSE 42/6575 | 76/6575 | 79/6575 |
| translate-submodularity (Aubry) | FALSE 76/30375 | 132/30375 | 126/30375 |
| no non-Christoffel local minima under adjacent swaps | FALSE 6/4900 | 14/4900 | 9/4900 |

So any proof in d ≥ 3 must be global.

**Mechanism found (numerical/LP evidence): convexity + reflection positivity.**
- **Jensen.** If B ≥ 0 in A's eigenbasis, log tr W is convex and D_n-invariant in the A-run vector, so c ∈ conv(D_n·k) gives tr C ≤ tr W.
  - One-sided coverage: 972/1506 non-Christoffel classes (N ≤ 14).
  - Both letters: 1392/1506.
  - Recursing down the Christoffel tree and chaining edges: 794/834 (N ≤ 13); stuck examples start at BBABABBAA.
- **Reflection positivity (RP).** For PD letters, tr(XLYR)² ≤ tr(XLY·rev L)·tr(X·rev R·YR), by splitting the axis letters into square roots and Cauchy–Schwarz (Hilbert–Schmidt).
- **LP test** (`jrp_lp.py`):

  | constraints | N = 9 | N = 10 | N = 11 |
  |---|---|---|---|
  | Jensen (both letters, all levels) + RP | complete | complete | complete |
  | Jensen (A-runs, level 0) + RP | misses 4 | misses 1 | misses 11 |
  | RP alone | misses 20 | misses 37 | misses 74 |

- **Interpretation.** It explains the counterexample pattern: positive non-PD B has convexity but no RP and fails; general PD has RP but no convexity and fails.
- **Conjecture.** If a PD pair is "doubly positive" (each letter ≥ 0 in an eigenbasis of the other) at every level of the Christoffel tree, then Christoffel words minimize the trace.

**Proved (paper Prop "highd"), any dimension:**
1. A positive diagonal, B symmetric ≥ 0 (no PD needed): the Christoffel word minimizes tr whenever n | m or n ≤ 3 (n = number of B's), and whenever c lies in the dihedral hull of k. Proof: log-convexity + Jensen; for n ≤ 3, D_n = S_n gives Schur-convexity.
2. A PD, B ANY symmetric matrix, n = 2: tr(AˣBA^{m−x}B) = Σ e^{xα_i+(m−x)α_j}B_ij² is convex and symmetric, so the Christoffel word minimizes.
- Sanity check (`partial_check.py`): 0/5100 violations for item 1 in the positive non-PD class, where the full conjecture fails, with violations only at n ≥ 4 and n ∤ m (n = 4: 218, n = 5: 310, …). Item 2: 0/1500 violations with B indefinite.

### General certificate search (Jensen + RP): works for N ≤ 12, provably fails at N = 13

Request: find an all-N pattern of Jensen + reflection-positivity (RP) steps. Status: **fails as written.**

- **Dual certificates** (`dual.py`, env NN, TG) for words that Jensen chains miss are tiny.
  - BBABABBAA: one RP inequality on C itself, 2·x_C ≤ x_C + x_W.
  - BBBABABBBAA: two steps, C → V=BBBABABBABA → W.
- **Pattern: C-anchored RP.** If tr C ≤ tr V is known and an axis reflects V into (C, W), then tr C² ≤ tr V² ≤ tr C·tr W, so tr C ≤ tr W. (The "half-RP" rule V → (V, W) is valid for every PD pair but is weak on its own: `halfrp.py`.)
- **Jensen + C-anchored RP closure** (`crp.py`):

  | N ≤ | 12 | 13 | 14 | 15 |
  |---|---|---|---|---|
  | classes not reaching C | 0 / 468 | 4 / 834 | 4 / 1506 | 26 / 2714 |

  - C-anchored RP alone misses 716/834 at N ≤ 13.
- **Full LP (all Jensen + all single-axis RP) at N = 13 is UNBOUNDED** for exactly those 4 classes:
  - BBBABAABBAABA, BBABABABBABAA (m=6);
  - BBABAABABABAA, BBABAAABABBAA (m=7).
  - So no certificate of this type exists for all N.
- **The conjecture survives.** For those 4 words, in 2×10⁴ random entrywise-positive pairs (d = 3–5), the minimum of tr W / tr C was 1.00000001.
- **Next candidates** for a stronger certificate family (not tried):
  - multi-axis chessboard estimates;
  - RP/Jensen on words of length 2N or kN (tr W^k), which adds variables that may close the gap;
  - Jensen with respect to non-tree substitutions.

### Continuing: do the positivity classes satisfy the conjecture's hypothesis? (No.) Class-a mechanism hunt

- **Adversarial check of the 4 LP-uncertified N=13 words** (`adv13.py`, L-BFGS, 40 restarts): no violation in classes a and p for d = 3–5. The minimum log-ratio is about 1e-13, reached at degenerate pairs.
- **Double positivity at tree levels** (`dpos.py`, `dpos2.py`; sign-balanced test of entrywise ≥ 0 in the eigenbasis of the other letter): **FAILS for most positive-class pairs.**
  - Class a, d=4: 262/400 fail already at level 0, because A is not ≥ 0 in B's eigenbasis.
  - Only 4/1600 pairs are doubly positive to depth 6. Those 4 satisfy the conjecture (0/2124 comparisons).
  - **Consequence:** the full Jensen+RP LP certificates use rows that are *invalid* for class a/p. The earlier remark that "the positivity classes fit the pattern" was wrong and is corrected in the paper.
- **Valid ingredients in class a** (A positive diagonal, B entrywise-positive PD): A-run Jensen at level 0, plus RP.
  - `jrp_lp.py` MODE A0 misses at N=9: BBBBBABAA, BBBBABABA, BBBABBBAA, BBBABBABA. At N=10 it misses BBBBABBABA.
  - Adversarially (`adv_a.py`, d=3–6) all of these hold.
- **MODE L0** (level-0 Jensen in both letters + RP) certifies everything for N ≤ 11. But the B-run rows are false in class a (`brows.py`): 24/361 pairwise inequalities are violated, e.g. tr(BBABBAAAAA) > tr(BBBABAAAAA) by a factor e^0.61.
- **Refinement A = A'^r** (`refine.py`): A' is still positive diagonal, so the LP runs on words in {A', B}.
  - r=2 certifies 2 of the 4 N=9 words; r=3 certifies none.
  - Adding Araki–Lieb–Thirring rows, tr((XY)^k) ≤ tr((X^jY^j)^{k/j}) with X, Y palindromes (hence PD), certifies nothing more.
- **B-run log-convexity in class a** (`brun.py`): fails, though rarely (5/1500, worst 0.009).
- **Three isolated A's**, F(l) = tr(A B^l1 A B^l2 A B^l3), minimized at the balanced l (= Christoffel):
  - Class a: 0 violations in 1.3e6 ill-conditioned comparisons (`m3hard.py`, matrix-log generator). Also 0 for k = 4, 5 single A's (`m3rh.py`).
  - General PD: **fails**, 48/1.3e6, e.g. n=5, l=(0,1,4). This is consistent with Hillar–Johnson tr(ABA²B²) < 0.
  - Correction: my earlier random/L-BFGS runs (`m3gen.py`, `m3conv.py`) suggested that general PD holds and that F is log-convex. Those generators were too well-conditioned. **Do not trust them.**
  - Robin-Hood monotonicity in class a fails (606/441000, e.g. F(0,2,4) < F(0,3,3)). Restricted to l with all runs ≥ 1, there were 0/117000 failures.
  - Transfer function g(t) = tr(A B^t A B^{s−t} A B^c) (`m3gconv.py`): non-convex on [0,s] in 25/2000 pairs for c=0, 1/2000 for c=½, and **0/2000 for c = 1, 2, 3**.
- **Sub-lemma candidate (class a):** for integer c ≥ 1, t ↦ tr(A B^t A B^{s−t} A B^c) is convex on [0,s].
  - Together with the separate A²-word comparisons, this would give the three-A case.
  - The mechanism is open. It is not three-lines interpolation: |F(l+iy)| ≤ F(l) fails 36/3000 for general PD.

### Three-A case in class a: reduction to a weak transfer inequality

- **Notation.** With X_t = A^{1/2} B^t A^{1/2}, F(a,b,c) = tr(A B^a A B^b A B^c) = tr(X_a X_b X_c). This is fully S₃-symmetric.
- **H is signed.** H_c = (M D^c M)∘M in B's eigenbasis has negative entries in 15–20% of class-a pairs (`hpos.py`), so the direct Cauchy–Schwarz proof fails.
- **Discrete log-convexity** F(c,u+1,v+1)² ≤ F(c,u+2,v)·F(c,u,v+2):
  - small range (c ≤ 3, s ≤ 7): 0 violations for c ≥ 1 in class a, 275 for c = 0 (`hpos.py`). At scale: 0 / 526,650 class-a pairs, versus 83 / 73,239 general-PD pairs (`sub_big.py`).
  - indefinite entrywise-positive B: fails about 29% (`sublemma_hyp.py`).
  - **Larger range (c ≤ 6, s ≤ 12): FALSE in class a.** There are 38 + 61 float candidates (`sub_big2.py`). The 38 checked are all confirmed in 60 digits (`sub_mp.py`). All lie at the centre of a line with c = 1, s ∈ {8, 10, 12}, with relative size 1e-9 to 2e-7, e.g. F(1,5,7) < F(1,6,6). This does not contradict the conjecture, since (1,6,6) is not balanced.
- **Weak transfer inequality (what the reduction needs):** for 0 ≤ p ≤ c ≤ s−p and c ≥ 1, F(c, p, s−p) ≥ F(c, ⌊s/2⌋, ⌈s/2⌉) (`sub_mid.py`).
  - class a: 0 float candidates among 280,893 pairs (d = 3, 4; c ≤ 6, s ≤ 12).
  - general PD: 55 violations, confirmed in 60 digits, mostly at (c,p,s) = (1,0,4).
- **Reduction (proved, modulo the weak inequality).**
  1. Sort l. If l = (0,0,n), i.e. the word A³Bⁿ, apply A-run Jensen: (2,1,0,…) is in the dihedral hull of (3,0,…). This step is valid in class a and gives tr(A²BABⁿ⁻¹) ≤ tr(A³Bⁿ). The new l = (0,1,n−1) has middle coordinate 1.
  2. Otherwise fix the middle coordinate c ≥ 1. Then min ≤ c ≤ max, and the weak inequality lets us replace (min, max) by its balanced split.
  3. The sum of squares strictly decreases while max − min ≥ 2. The process stops at the balanced vector, which is the Christoffel word.
- **Open.** A proof of the weak inequality. It is false for general PD, so any proof must use B ≥ 0 in A's eigenbasis.

### Attempt at the weak transfer inequality (scripts in `poc/ordering/dim3/threeA/`)

- **Identity (proved; checked numerically to ~1e-14 in `ident.py`).** Let h = s/2, q = s−p, e = (q−p)/2, C = B^eA − AB^e (antisymmetric), and K = B^p C B^{p/2}. Then
  F(c,p,q) − F(c,h,h) = tr(K Kᵀ A B^{c−p}).
  - Proof: expand −CB^pC into four terms. Two of them are ±F(p,h,c+e) and cancel by S₃-symmetry. The other two are F(c,p,q) and −F(c,h,h).
- **Endpoint c = p (all PD pairs):** the right side is tr(KKᵀA) ≥ 0.
- **Endpoint q = c (all PD pairs):** reflection positivity on the word A B^c A B^h A B^h. Cut at the first A and at the point of the opposite B^h splitting it as B^{p/2}B^{h−p/2}. This gives F(c,h,h)² ≤ F(c,p,c)·F(h,c,h).
- **Endpoint checks** (`ident.py`): 20,000 hard general-PD pairs × 26 endpoint cases, 0 violations.
- **Caveat:** both endpoints compare with the real midpoint h = s/2. This matches the needed ⌊s/2⌋, ⌈s/2⌉ only when s is even.
- **Special case F(c,0,2c) ≥ F(c,c,c), class a:**
  - In A's basis the difference is ½ Σ E_ijE_ilE_jl α_jα_l(α_j+α_l−2α_i) with E = B^c ≥ 0.
  - Symmetrizing the fully symmetric weight gives Σ_sym x²y − 6xyz ≥ 0 by AM–GM.
  - This is only Prop highd(1)'s instance tr(A²BAB²) ≥ tr((AB)³) with B → B^c, so it is nothing new.
- **Interior cases p < c < q: open.** In E = B^u's eigenbasis (p = 0), the difference is ½ Σ_j w_j ε_j^ρ.
  - Class a: G(ρ) ≥ 0 for every tested ρ ∈ [0,6] (`tail.py`). It fails for ρ < 0.
  - General PD: fails at ρ = 0.25, 0.5 and at large ρ.
- **Failed routes:**

  | route | script | outcome |
  |---|---|---|
  | tail sums of w from the top eigenvalue ≥ 0 | `tail.py` | false in 32/20000 class-a pairs |
  | Descartes' rule (≤ 1 sign change in w) | `signs.py` | about 8% of class-a pairs have ≥ 2 sign changes |
  | triangle products M_jkM_klM_lj ≥ 0 in B's basis | `tri.py` | false in 13–35% of class-a pairs |
  | SLSQP adversarial search, d = 3–5 | `adv.py` | no counterexample in class a |
  | indefinite entrywise-positive B | `hyp.py` | fails massively, so PD is essential |

### Interior cases: a sharper conjecture (exploratory, numerical)

- **Setup.** By the identity, F(c,p,q) − F(c,h,h) = tr(Z R), with
  - Z = sym(KKᵀA), K = B^p C B^{p/2}, C = [B^e, A], e = (q−p)/2;
  - R = B^{c−p}.
  In class a, R is *doubly nonnegative* (DNN: PSD and entrywise ≥ 0) for integer c ≥ p, and it commutes with B.
- **Commutant-DNN conjecture (class a).** tr(Z R) ≥ 0 for **every** R = f(B) that is PSD and entrywise ≥ 0.
  - For s even, this implies the weak transfer inequality for every integer c ≥ p. That includes c > q, which the reduction doesn't need.
  - Test method: an exact LP over the eigenvalues r ≥ 0 of R, with constraints V diag(r) Vᵀ ≥ 0 (`comm.py`, `comm3.py`).
  - Results: 0 failures in 9,000 (p = 0) plus 27,000 ill-conditioned tests across (p,q) ∈ {(0,1),(0,2),(0,3),(0,4),(0,6),(1,2),(1,3),(1,5),(2,5)}, d = 3–7.
  - The normalized minimum stays strictly positive (≥ 2e-5).
  - Equivalent dual form: there is an entrywise-nonnegative symmetric Λ with diag_B(Z − Λ) ≥ 0. Here diag_B is the diagonal in B's eigenbasis, i.e. the pinching onto the commutant of B.
- **The exponent structure matters** (`comm2.py`). Keep B's eigenvectors but replace B^{q/2} by g(B):

  | g | failures |
  |---|---|
  | λ^0.1 | 2/1500 |
  | λ^0.3, λ^7, λ^15 | 0 |
  | random increasing | 4/1500 |
  | random | 21/1500 |
  | λ^(−1) | 39/1500 |

  So the statement is not purely about eigenvectors. A proof must use the link between the eigenvalues of E and of B, which makes it harder.
- **Routes that fail:**

  | route | script | outcome |
  |---|---|---|
  | Z ∈ PSD + entrywise-NONNEG (holds for all DNN R, commuting or not) | `dnn.py` | fails ~40% for p = 0; ~1/150 for p ≥ 1 |
  | free trace-SOS certificate in letters S = A^{1/2}, B (nonneg words + Gram forms tr(KᵀYK), Y ∈ {I, B, SBS, B³, SB³S, B⁵, …}) | `sos.py` | infeasible, even for the known case tr(A²B²AB) ≥ tr((AB)³) |
  | explicit dual splits Λ = 0 / offdiag(AE²A² + A²E²A) / positive offdiag of Z | `dual_inspect.py` | 15% / 20% / 4.5% fail |
  | per-apex PSD + NN split of the weights (α_j+α_k−2α_i)/2 | — | impossible: the diagonal α_j − α_i is negative |
  | walk symmetrization alone (5-cycle for (1,0,4)) | — | gives a polynomial that can be negative, so PD must enter |

  On the trace-SOS route: the known proofs are coordinate arguments (AM–GM on the diagonal entries α), which a free trace-polynomial certificate cannot express.
- **Smallest open case:** F(1,0,4) ≥ F(1,2,2), i.e. tr(A²B⁴AB) ≥ tr(ABAB²AB²) for A positive diagonal and B DNN. This is exactly where general PD pairs fail.

### Three-A: p = 0 proved for even s; reduction to a unit-step lemma

- **Proved (class a), p = 0 and s even:**
  1. A-run Jensen (Prop highd(1)): positions (1,1,1) at 0, c, 2c are the midpoint of (2,1) at 0, c and its reflection about c. So F(c,c,q−c) ≤ F(c,0,q). This uses only B ≥ 0 entrywise.
  2. The c = p endpoint (if c ≤ q−c) or the q = c endpoint (otherwise) then gives F(c,c,q−c) ≥ F(c,q/2,q/2).
  - This covers the smallest previously open case: tr(A²B⁴AB) ≥ tr(ABABAB³) ≥ tr(ABAB²AB²).
  - Numerical check (`p0even.py`): 0 failures, including step 1 for indefinite entrywise-nonnegative B.
- **General PD counterexamples to (1,0,4) break at the Jensen link** (`cex104.py`). F(1,0,4) < F(1,1,3), with F(1,0,4) even negative, while F(1,1,3) ≥ F(1,2,2) holds as proved.
- **Unit-step map** (`stepmap.py`; 575k class-a pairs, d = 3,4, c ≤ 6, s ≤ 12; all float candidates confirmed in 60 digits). Steps are F(c,p,q) ≥ F(c,p+1,q−1):

  | offset (p+1) − c | float candidates |
  |---|---|
  | ≤ +2 | 0 (≈1.2e8 tests) |
  | +3 | 86 |
  | +4 | 295 |
  | +5 | 164 |

  Examples at offsets ≥ +3: F(1,3,5) < F(1,4,4), F(1,4,6) < F(1,5,5).
- **Unit-step lemma (conjecture, class a).** For c ≥ 1, 0 ≤ p ≤ c ≤ q, q ≥ p+2: F(c,p,q) ≥ F(c,p+1,q−1). This is a transfer from the largest part to the smallest.
  - Each step lowers Σl², and it always applies to the sorted (x ≤ y ≤ z) with z − x ≥ 2, fixing y. (If y = 0, use the A³Bⁿ Jensen move.)
  - So the lemma implies the three-A conjecture.
  - It fails for general PD at (1,0,4); the SLSQP search `mono_adv.py` missed this, a reminder that local adversarial search is weak here.
- **LP certificates** (`lp3.py`, `lp3x.py`) in log-trace variables over sorted triples. Rows: A-run Jensen (2-point), RP cuts with three-A integer outcomes, endpoint rows.

  | rows | outcome |
  |---|---|
  | J + RP (+E) | misses from n = 6 on (endpoint rows add nothing); matches the earlier jrp_lp MODE A0 misses at N = 9 |
  | + all unit steps with p+1 ≤ c ≤ q | certifies every n ≤ 11 |
  | + any single unit step | suffices only at n = 7 |
- **Failed route** (`wpos.py`): W = KKᵀ entrywise ≥ 0 would give every c ≥ p at once. W has a negative entry in 0.1–3% of class-a pairs, so this fails.
- **Smallest instance not covered by proved rows:** n = 6, e.g. F(2,1,3) ≥ F(2,2,2), i.e. tr(AB²ABAB³) ≥ tr((AB²)³). This is a p = c−1 unit step.

### Smallest open unit step F(2,1,3) ≥ F(2,2,2): certificate searches (all negative)

- **Triangle-tensor route** (`tensor.py`). In A's basis, F(a,b,c) = Σ α_iα_jα_k (B^a)_ij(B^b)_jk(B^c)_ki. The symmetrized tensor difference has negative entries in 100% of DNN samples, even for steps already proved. The proofs need AM–GM *across* α-monomials, so entrywise positivity is the wrong notion.
- **Mixed linear/semidefinite certificate** (`mixcert.py`, letters A and b = B^{1/2}). Rows: nonnegative words with even b-runs, A-run Jensen midpoints, Gram terms tr(Kᵀ b^kAb^k K).
  - Reproduces F(1,0,2) ≥ F(1,1,1), F(1,1,3) ≥ F(1,2,2), F(1,0,4) ≥ F(1,1,3), F(1,0,4) ≥ F(1,2,2), F(1,0,5) ≥ F(1,1,4).
  - **Infeasible** for F(2,1,3) ≥ F(2,2,2) and F(1,2,3) ≥ F(2,2,2).
- **Richer version** (`mixcert2.py`, letters S = A^{1/2}, b): Jensen with half-integer A-runs, plus Gram middles b^k and palindromes with 2 or 4 S's.
  - Min L1 residual: 1e-7 for (1,1,3) (certified), but 0.071 for F(2,1,3) ≥ F(2,2,2). No certificate in this family.
- **4-cycle identity (c = 2 only; verified, `cyc4.py`).** With N = B²AB² and b_k = B e_k:
  - F(2,1,3) − F(2,2,2) = Σ_k ⟨A b_k, N(α_k I − A) b_k⟩ = ⟨N, ½(BABA + ABAB) − AB²A⟩.
  - Every sample has a negative per-k term, so the termwise argument fails.
  - For c ≥ 3 the two middle edges are B^{c−1} and B, which is not symmetric, so the same reflection trick is unavailable.
- **Conclusion.** The unit step with 0 < p < c needs an ingredient beyond Hölder/Jensen plus trace-SOS. The ρ = 1 AM–GM proof would apply if B were entrywise ≥ 0 in the eigenbasis of B^{(c−1)/2}AB^{(c−1)/2}, which fails in general.

### Reduction of the class-a unit steps to one inequality for nonnegative pairs (exploratory; scripts in `poc/ordering/dim3/threeA/core/`)

Here a *nonnegative pair* (P,N) means both P and N are positive semidefinite and entrywise ≥ 0.

- **Positivity is essential for p ≥ 1 steps too** (`hjneg.py`, `hjpush2.py`).
  - There are positive definite pairs at d = 3 with F(2,1,3) < F(2,2,2): take a Hillar–Johnson-type pair (P,Q) with tr(PQP²Q²) < tr((PQ)³), and set B = Q, A = Q^{−1/2}PQ^{−1/2}.
  - In A's eigenbasis that pair has B₁₂B₂₃B₃₁ < 0. At d = 3 the class-a condition is exactly B₁₂B₂₃B₃₁ ≥ 0 after sign flips.
  - Scaling any one off-diagonal B entry of that pair to 0 turns the gap strongly positive.
  - Random sampling had shown only p = 0 failures; that was misleading.
- **d = 3 forms of the gap** (`d3w.py`). Write the centered gap as D = tr(ZE·CCᵀ), C = [Z,E].
  - In d = 3, C = [w]×, so D = |w|²·tr(S) − wᵀSw with S = sym(ZE).
  - Hence for d = 2, or when rank B ≤ 2, D = ½‖C‖²·tr(ZE) ≥ 0 for all PSD pairs.
  - The nontrivial zeros of D in class a (`zgap.py`) lie on this rank-2 boundary.
- **CP reduction (verified identity).** Let B = MMᵀ with M ≥ 0 entrywise; for d ≤ 4 every DNN B has this form. Put P = MᵀAM and N = MᵀM, a nonnegative pair. Then
  tr(A B^{k₁} A B^{k₂} A B^{k₃}) = tr(P N^{k₁−1} P N^{k₂−1} P N^{k₃−1}).
  - The class of nonnegative pairs (with N completely positive) maps to itself under this substitution, so it iterates.
  - Consequence: every class-a unit step with p ≤ c follows from the **fill-an-empty-run lemma** for nonnegative pairs:
    tr(P N^{c'} P² N^{q'}) ≥ tr(P N^{c'} P N P N^{q'−1}), with c' = c−p and q' = q−p.
  - c' = 0 is the endpoint already proved for all PSD pairs.
  - The smallest open case is the **core inequality**: tr(PNP²N²) ≥ tr((PN)³) for nonnegative pairs. F(2,1,3) ≥ F(2,2,2) and the whole centered family F(p+1,p,p+2) ≥ F(p+1,p+1,p+1) reduce exactly to it.
  - The known class-a failure F(1,3,5) < F(1,4,4) reduces to a step that keeps an empty run empty, consistent with the lemma.
- **Numerics for the lemma** (`dnnpair.py`, `dnnp0.py`, `dnnp0b.py`, `dnnexact.py`, `verify.py`).
  - Adversarial L-BFGS over completely positive pairs finds no violation, with minima at equality. Cases covered: d = 3, 4 with q' ≤ 5, c' ≤ q'; d = 3 with c' > q' up to (6,0,2); d = 5 for small cases.
  - An exact 3×3 nonnegative parametrization, seeded near a near-violator found by `rotsearch*.py`, finds no violation. One apparent violation left the class and was discarded.
  - The paper's statement that the conjecture survives "when both letters are positive definite and entrywise positive" covers this lemma.
- **Proof attempts for the core inequality (all negative).**
  - *Exact LP* with monomials × minors/dets (`corelp.py`): infeasible.
  - *SOS* with entry multipliers (`coresdp.py`): the first-order (SCS) solver reported L1 residual 2.6 at scale 972, and 0.12% with a tr P + tr N multiplier. These SCS figures are not reliable; see the exact residuals below.
  - *Walk-level RP certificate* (`walkcert.py`): certifies (1,0,2) ≥ (1,1,1) in class a but not (1,1,3) ≥ (1,2,2).
  - *Kernel-vector form (d = 3).* D = |w|²(tr(PN) − x̂ᵀPNx̂), x̂ ∈ ker[P,N]. The covariance condition ⟨Px̂,Nx̂⟩ ≥ (x̂ᵀPx̂)(x̂ᵀNx̂) would give D ≥ 0 for all PSD pairs, but it fails for 46% of nonnegative pairs (`covtest.py`).
  - *Hadamard-power homotopy* (`hadpath.py`). P(s) = D_P R^{∘s} D_P stays nonnegative and PSD for s ≥ 1 at d = 3 (FitzGerald–Horn) and tends to diagonal, the proved case. The gap is not monotone in s (it rises somewhere in 32% of samples).
  - *Matrix-weighted SOS* (`flagclar2.py`, `flagclar3.py`): terms n_ab·Σ P_ij Q[(i,m),(j,m′)] m m′, the P↔N mirror, and a P⊗N-weighted block, plus the LP rows.
    - The first-order (SCS) residual of 0.074 was a solver artifact. The exact (Clarabel) L1 residual of the same problem is 120 at scale 972 (`flagclar2_l1.py`).
    - After support pruning (blocks 108 → ~27; soundness checked by recovering a planted certificate, `flagclar_plant.py`), the exact interior-point (Clarabel) solve returns **primal infeasible**.
    - The dual functional (`flagclar3d.py`) is a symmetric pseudo-distribution, not a point evaluation. So this is no counterexample: higher degree or new generators are needed.
  - *Graph-Laplacian generators* (`lapcert.py`), using Diag(N1) ∓ N ⪰ 0 for N ≥ 0: infeasible. The ansatz is too weak; it does not even recover the diagonal-P case (`lapcert_diag.py`).
- **Diagonal-gauge normalization (verified; not yet exploited).** The map (P,N) ↦ (ΔPΔ, Δ⁻¹NΔ⁻¹), with Δ positive diagonal, preserves nonnegative pairs and every tr((PN)^k). Writing Δ² = diag(eˣ), tr(PNP²N²) becomes Σ_ij (NPNP)_ij (PN)_ji e^{x_j−x_i}, which is convex in x. So it suffices to prove the core inequality at the minimizing (balanced) gauge, where Σ_j Z_ij = Σ_j Z_ji with Z_ij = (NPNP)_ij (PN)_ji.
- **Balanced-gauge eigenvalue lemma (d = 3; conjecture with strong numerics).**
  - *Reduction.* Let (P_b,N_b) be the balanced gauge, the minimizer of the convex gauge function above. Then D(P,N) ≥ D(P_b,N_b), because tr((PN)³) is gauge invariant. For d = 3, D = |w|²·tr S − wᵀSw ≥ |w|²(λ_min + λ_mid)(S), with S = sym(PN). So it suffices that **λ_min + λ_mid of sym(P_bN_b) ≥ 0 at the balanced gauge**.
  - *Effect of balancing* (`balanced.py`, `balanced2.py`). Before balancing, the condition holds in 18% of random nonnegative pairs and the covariance condition in 57%. After balancing (log-domain BFGS, gradient < 1e−9), the eigenvalue condition holds in 19255/19255 pairs; the covariance condition fails in 3.
  - *Adversarial search* (`baladv.py`, `baladvn.py`; exact 3×3 nonnegative parametrization; both the trace-normalized and the scale-free objective (λ₁+λ₂)/(|λ₁|+|λ₂|)). It drives the condition to 0 only in degenerate limits. Re-evaluated at 60 digits (`balhp.py`, `balhp2.py`), the double-precision values −2e−9 and −1.3e−8 become +7e−12 and +3.6e−8. The limits are: both matrices nearly rank one along a common direction, or both nearly rank two (where D = ½‖C‖²tr(PN) ≥ 0 anyway).
  - *Gauge-free Perron shortcut* (`perron.py`). Since the gauge function is the entry sum of a diagonally similar copy of W = (NPNP)∘(PN)ᵀ, one might hope ρ(W) ≥ tr((PN)³) suffices. It fails for every sample (ρ(W) ≈ entry sum/d).
  - *Higher dimensions* (`balanced_d.py`). The analogous sufficient condition, that the two smallest eigenvalues of S sum to ≥ 0, holds at the balanced gauge in only 51%, 16% and 3% of pairs for d = 4, 5, 6. This route is specific to d = 3.
  - *Certificate modulo balance equations* (`flagbal.py`). Adding the balance polynomials (degree (3,3), free coefficients) to the matrix-weighted SOS of `flagclar3.py` is still primal infeasible.
  - *Status.* If the lemma is proved, it gives the 3×3 core inequality, hence F(2,1,3) ≥ F(2,2,2) and every centered step F(p+1,p,p+2) ≥ F(p+1,p+1,p+1) in class a at d = 3. (For d = 3, a DNN B is completely positive with square M, so P and N are 3×3.)
- **Symmetry-reduced certificate search with exact residuals** (`symcert.py`).
  - *Reduction.* The target and the multiplier tr P + tr N are invariant under simultaneous index permutations and the swap P ↔ N (a group of order 12). So one Gram block per multiplier orbit suffices, with its contribution summed over the group.
  - *Method.* Support pruning, then an exact interior-point solve (Clarabel) of the L1-residual problem. Soundness checked by recovering a planted certificate.
  - *Families.* S = plain SOS times a monomial; W = P-weighted SOS times a monomial (with its N-weighted image); T = P⊗N-weighted SOS; LP = monomials × {1, 2×2 minors, det}.
  - *Exact L1 residuals:*

    | target | families | residual / scale |
    |---|---|---|
    | D (degree 6) | S+LP | 84 / 972 |
    | D (degree 6) | W+LP | 120 / 972 |
    | D (degree 6) | W+S+LP | 34 / 972 |
    | D (degree 6) | W+S+T+LP | 31 / 972 |
    | D·(tr P + tr N) (degree 7) | W+S+LP | 66 / 4656 (1.4%) |
    | D·(tr P + tr N) (degree 7) | W+S+T+LP | out of memory (blocks ≈ 118 after pruning) |

  - *Status.* No certificate at degree ≤ 7 in these families. The relative residual falls from 3.5% to 1.4% between degrees 6 and 7. Going further needs isotypic block-diagonalization or more memory.
- **Single-matrix form of the core inequality.**
  - *Reduction.* Put Y = PN, so Yᵀ = NP. Then tr(PNP²N²) = tr(YᵀYᵀY) and tr((PN)³) = tr(Y³), hence D = tr(Yᵀ²Y) − tr(Y³). With S = sym(Y) and K = antisym(Y), D = 4·tr(S·KKᵀ).
    - The diagonal gauge acts on Y by diagonal similarity.
    - The balance condition reads diag(Yᵀ²Y) = diag(YYᵀ²).
    - Only the true balanced gauge makes the d = 3 eigenvalue lemma hold (`balstruct.py`): the equal-diagonal gauge gives 73%, balancing PN itself gives 10%.
  - *Exact formulas.*
    - d = 2: D = tr(Y)·(Y₁₂ − Y₂₁)².
    - d = 3 with real spectrum (`schurid.py`, verified to 1e−14): let T = QᵀYQ be the real Schur form, with eigenvalues a, b, c and off-diagonal entries x, y, z. Then **D = (a+b)x² + (a+c)y² + (b+c)z² + xyz**. So D ≥ 0 whenever |xyz| ≤ 27(a+b)(b+c)(c+a), by AM–GM. Only the cubic non-normality term can be negative, which is the Hillar–Johnson mechanism.
  - *Conjecture Y (stronger than the core).* If Y is 3×3, entrywise ≥ 0, with real nonnegative spectrum, then tr(Yᵀ²Y) ≥ tr(Y³). Products of two nonnegative PSD matrices are a special case.
    - Random tests (`ytest.py`, d = 3, 4): no violation.
    - Scale-free adversarial search on 1 − k̂ᵀSk̂/tr S (`yadv3.py`): reaches 0 only in degenerate near-rank-one limits.
  - *What does not suffice.*
    - Nonnegativity alone: the 3-cycle permutation violates the inequality.
    - Nonnegativity plus the necessary trace condition 3tr(Y²) ≥ (tr Y)²: violated (`yadv4.py`).
    - A sign argument: xyz < 0 in about half of the Schur forms for every eigenvalue order (`schur.py`).
  - So a proof must use real-rootedness quantitatively, to bound the cubic Schur term.
  - *Real-rootedness certificates (exploratory, failed).*
    - Sanity check (`discchk.py`, 4·10⁵ samples): every nonnegative Y with real spectrum and D < 0 has a negative eigenvalue. Conjecture Y survives.
    - Discriminant multiplier alone (`discmu.py`): no μ ≥ 0 with D·h − μ·disc ≥ 0 on nonnegative Y, for h ∈ {tr Y³, (ΣY)³, tr Y·(ΣY)², tr Y²·ΣY}. This is expected, because negative real eigenvalues are allowed there.
    - Adding the nonnegative-spectrum multipliers (`discmu2.py`, `discmu3.py`): test D·h = μ·disc + e₂·(nonneg. comb. of degree-4 monomials) + e₃·(nonneg. comb. of degree-3 monomials) + R, where R ≥ 0 on the orthant. A sampled LP (necessary condition) is infeasible.
      - h = tr Y³ comes closest: margin −0.0015 at ‖Y‖ = 1, with no coefficient at its bound (cap 10⁷).
      - h = (ΣY)³: margin −0.20.
      - h = tr Y·(ΣY)²: margin −0.037.
    - So a degree-6 certificate of this shape does not exist.
  - *Structural facts for a hand proof.*
    - D = 4(|k|²·tr S − kᵀSk), where k = (Y₃₂−Y₂₃, Y₁₃−Y₃₁, Y₂₁−Y₁₂) is the axis of K.
    - S alone is far from 2-positive under the hypotheses (`smid.py`): λ_min + λ_mid(S) < 0 in 17% of nonnegative real-spectrum samples, down to −757·tr Y. The proof must couple k to S.
    - No sign-pattern shortcut (`ksign.py`): when the k_i do not share a sign (no dominant 3-cycle orientation), D < 0 still occurs for nonnegative Y without the spectral hypothesis (1.8%). With it, D < 0 never occurs in either case.
- **Ray reduction to singular pairs (proved, any d) and reduction of the d = 3 core to a 2×2 lemma.**
  - *Hessian lemma (proved).* For any PSD N and symmetric V, D(I + V, N) has zero constant and linear part. Its quadratic part is tr(V²N³) − tr(VNVN²) = ½ Σ_mn (λ_m + λ_n)(λ_m − λ_n)² Ṽ_mn² ≥ 0, with λ the eigenvalues of N and Ṽ = V in N's eigenbasis (`hessP.py` confirms numerically).
    - The A-side analogue for F(2,1,3) − F(2,2,2) at A = I + V is ½ Σ Ṽ_mn² λ_mλ_n(λ_m² + λ_n²)(λ_m − λ_n)² ≥ 0, with λ the eigenvalues of B.
  - *Ray reduction (proved, any d).* D is cubic in P and vanishes to second order at P = tI, so along P(s) = tI + s(P − tI) the ratio D/s² is affine in s. Take t > λ_min(P).
    - The ray keeps the off-diagonal entries ≥ 0 and leaves the DNN cone at a singular point P* with s* > 1.
    - So D(P,N) ≥ 0 follows from q ≥ 0 and D(P*,N) ≥ 0. By the P ↔ N symmetry (tr(PNP²N²) is symmetric under transpose), the same applies to N.
    - Hence **the core inequality for d×d nonnegative pairs is equivalent to the core for pairs with both P and N singular** (checked end to end in `raycore.py`).
    - The same argument on the A-side shows that for fixed B, F(2,1,3) ≥ F(2,2,2) holds on all positive diagonal A iff it holds on the faces a_i = 0. The PD counterexample of `hjpush2.py` violates the face condition (60-digit check, `rayhj.py`: F(2,1,3)/F(2,2,2) − 1 = −14.5 on the face a₀ = 0), not the Hessian.
  - *d = 3: singular means CP-rank 2, then Gram form.* Write P = p₁p₁ᵀ + p₂p₂ᵀ and N = n₁n₁ᵀ + n₂n₂ᵀ, with p_i, n_j ≥ 0. Let G = [[G_p, X],[Xᵀ, G_n]] be the 4×4 Gram matrix. Then D = tr(G_p·XG_nXᵀXXᵀ) − tr((XXᵀ)³).
    - D is linear in G_p with an entrywise nonnegative weight. Minimizing over the feasible G_p (a 2×2 computation) lands either on G_p = XG_n⁻¹Xᵀ, the d = 2 case, which is proved, or on (G_p)₁₂ = 0. Likewise for G_n.
    - The relaxation to all 4×4 DNN (= CP) Gram matrices is harmless: adversarial minima of D are 0 for nonnegative vectors in R³ and R⁴, and negative for signed vectors (`gram4.py`).
  - *Cell model.* (G_p)₁₂ = (G_n)₁₂ = 0 means p₁, p₂ have disjoint supports, and so do n₁, n₂.
    - Writing z_ij = ⟨p_i, n_j⟩ ≤ a_ij b_ij cell by cell gives D = Σ_ij g_i h_j·z_ij (ZᵀZZᵀ)_ji − tr((ZZᵀ)³), where g_i = Σ_j a_ij² (+ slack) and h_j = Σ_i b_ij² (+ slack).
    - D is increasing in each g_i, h_j. In the 8 cell variables with zero slack, D has 144 terms; all 16 negative terms are monomials in z alone (`cellpoly.py`).
  - **Lemma H (open; equivalent to the core for rank-2 nonnegative pairs in any dimension, and sufficient for the d = 3 core).** For every entrywise nonnegative 2×2 Z = A∘B (Hadamard product, A, B ≥ 0), with g_i = Σ_j A_ij² and h_j = Σ_i B_ij²:
    Σ_ij g_i h_j·z_ij (ZᵀZZᵀ)_ji ≥ tr((ZZᵀ)³).
    - Numerics: the minimum over factorizations is ≥ T₃ for all 3000 random Z (`hadmin.py`).
    - The optimal factorization is a diagonal gauge of a = b = √z, i.e. A_ij² = z_ij x_i y_j (rank-one ratio to 1e−8, `hadopt.py`).
    - The inequality is tight: the median of min/T₃ − 1 is 6e−4, its minimum 2e−13 (`hadopt2.py`). Equality holds at Z = J with a = b = 1.
    - So Lemma H is a 6-parameter inequality: Z (4 entries), x₁/x₂ and y₁/y₂.
  - *Failed certificates for Lemma H.*
    - Pairwise AM–GM: some negative terms are not midpoints of any pair (`amgm.py`).
    - SAGE relative-entropy certificate on the 8-variable polynomial: infeasible (`sage.py`). The interior zero at a = b = 1 forces exact tightness.
    - Decoupled Cauchy–Schwarz bounds on g_ih_j that drop the rank-one coupling are too lossy (`csbound.py`, `csbound2.py`).
  - *Other routes that failed on the way.*
    - Even/odd split in the cycle product β = B₁₂B₂₃B₃₁: neither part has a sign (`betasplit.py`).
    - Nonnegative coefficients of G as a cubic in a: false; mixed coefficients are negative in about 40% of cases (`acoef3.py`).
    - A loose 2×2 face lemma with independent X₁, X₂, X₃: false (`face2.py`).
    - Normalizing the face to A = diag(0,1,1) by a gauge: invalid, because powers of B are not gauge-covariant (`facepi.py`).
  - *Lemma H, further structure (exploratory).*
    - *Equivalent contraction form (Lemma C).* Lemma H holds iff, for positive diagonal D_g, D_h and Z ≥ 0 with ZD_h⁻¹Zᵀ ⪯ D_g, we have tr(ZZᵀD_gZD_hZᵀ) ≥ tr((ZZᵀ)³). (By 4×4 DNN = CP, every such Gram matrix comes from a cell configuration.)
    - **Positivity is needed here too.** For signed Z, Lemma C is false (`lemC3.py`). In Z's SVD basis, with X = Σ⁻¹ĜΣ⁻¹, the left side equals tr(X(C∘Ĥ)), where C = [[σ₁⁶, m/2],[m/2, σ₂⁶]] and m = σ₁²σ₂²(σ₁²+σ₂²). C has det C = −¼σ₁⁴σ₂⁴(σ₁²−σ₂²)² < 0. So X = Ĥ⁻¹ + t·vvᵀ along a negative direction of C∘Ĥ drives the left side to −∞. Optimizers miss this because the crossing happens at t ≈ 4·10⁴ (`lemC.py`/`lemC2.py` minima ≈ 0 are underflow or optimizer artifacts; 50-digit recheck in `lemC.py`).
    - *Exact partial minimization.* For Z ≥ 0 the weights W_ij = Z_ij(ZZᵀZ)_ij are ≥ 0, so the left side increases in g. The minimum over the constraint hyperbola is ωᵀ(ZD_h⁻¹Zᵀ)ω with ω_i = √((Wh)_i). So Lemma H ⇔ Σ_j (Zᵀω)_j²/h_j ≥ T₃ for all h > 0 (`hfree.py` confirms numerically).
      - Dropping the coupling (Σ_k W_ik h_k ≥ W_ij h_j) gives an h-free bound that fails (99.8%).
      - Pairwise AM–GM on the gauge posynomial gives tr((ZᵀR)²) with R = √(Z∘ZZᵀZ). That is provably ≤ T₃, so it is useless.
    - *Schur-product split.* D = D₀ + ⟨R, Ã∘B⟩ with Ã_ij = ½a_ia_j(a_i+a_j) = (a^{3/2})(a^{3/2})ᵀ + ε·[[0,1],[1,0]] and ε = ½a₁a₂(√a₁−√a₂)². The rank-one part contributes ≥ 0 (Schur product theorem), leaving the single term 2εR₁₂B₁₂. Bounding it by D₀ alone fails, since |R₁₂|/(B₁₂√(B₁₁B₂₂)) is unbounded (`r12.py`).
    - *Interior zero set* (`zeros.py`, `zeros2.py`): A has equal rows and B has equal columns (a₂ⱼ = a₁ⱼ, b_i2 = b_i1), so Z = βαᵀ is rank one and g₁ = g₂, h₁ = h₂. The Hessian at a = b = 1 has a 5-dimensional null space.
    - *SOS attempts on D(x², y²)*, using a Newton-polytope basis split into 64 parity blocks (`sosH*.py`, `sosHm.py`, `sosHfr*.py`):

      | multiplier | basis | facial reduction | L1 residual / scale |
      |---|---|---|---|
      | none | 720 | no | 0.021 / 96 (stable under tight tolerances) |
      | Σa | 1576 | no | 1.1e−4 / 384 (stable) |
      | Σa | 1148 | yes, on the zero set | 0.10 / 384 (inaccurate) |
      | (Σa)(Σb) | 3240 | no | out of memory |

      - With no multiplier, no SOS exists.
      - With Σa the result is inconclusive: the small residual vanishes under the necessary kernel constraints. Either no certificate of this shape exists, or the numerical rank cut (1e−9) over-reduces.
  - *Lemma H as a biquadratic stencil (exact reformulation).*
    - *Boundary parametrization (proved).* For any ω, ψ > 0, put g = (Zψ)/ω and h = (Zᵀω)/ψ componentwise. Then [[D_g, −Z],[−Zᵀ, D_h]] is a singular symmetric M-matrix with (ω, ψ) in its kernel, hence PSD. Conversely every boundary point arises this way.
    - So Lemma H ⇔ Φ(ω, ψ) = Σ_ij Z_ij(ZZᵀZ)_ij (Zψ)_i(Zᵀω)_j/(ω_iψ_j) ≥ tr((ZZᵀ)³) for all ω, ψ > 0.
      - At the top singular pair, Φ = σ₁²(σ₁⁴+σ₂⁴) ≥ σ₁⁶ + σ₂⁶.
    - With X = ω₂/ω₁ and Y = ψ₂/ψ₁, the polynomial P = XY(Φ − T₃) is a biquadratic in (X, Y) (`biq.py`). Its eight outer coefficients are nonnegative polynomials in Z = [[p,q],[r,s]]; only the centre coefficient is negative.
    - Lemma H ⇔ P ≥ 0 on the open quadrant ⇔ 4AC ≥ B² wherever B(Y) < 0, writing P = A(Y)X² + B(Y)X + C(Y).
      - 4AC − B² is an irreducible quartic in Y with 253 terms (`disc.py`).
      - Neither sufficient condition holds: pairwise AM–GM on opposite stencil entries fails in 78% of samples, and 4AC ≥ B² for all Y fails in 97% (`biq2.py`).
    - *Equality set (exact, `zchk.py`).* Z = βαᵀ, X = β₂/β₁, Y = α₂/α₁.
  - *SOS for P(x², y²)* (`sosB.py`, `sosBfr*.py`):

    | multiplier | L1 residual / scale |
    |---|---|
    | 1 | 4.5 / 96 |
    | (1+X)(1+Y) | 0.31 / 384 |
    | (1+X)²(1+Y)² | 0.039 / 1536 |
    | (1+X)³(1+Y)³ | 0.015 / 6144 |
    | (p+q+r+s) | 9.7 / 384 |
    | (1+X)(1+Y)(p+q+r+s) | 0.049 / 1112 |

    - The falling residuals are misleading. Exact facial reduction on the equality set gives residual 32 / 1536 at (1+X)²(1+Y)². This uses the fact that every SOS term must vanish there, and since the set is monomially parametrized the kernel is exact, with no numerical rank cut. So **no SOS certificate exists with these multipliers**; the near-certificates violate the forced vanishing.
  - *X-split in the SVD basis (proved identity, `xsplit.py`).* LHS − T₃ = (σ₁³−|σ₂|³)²Ĥ₁₂²/det Ĥ + tr((X−Ĥ⁻¹)(C₊∘Ĥ)) + 2δX₁₂Ĥ₁₂, with C₊ rank-one PSD and δ = ½σ₁²σ₂²(|σ₁|−|σ₂|)².
    - The first two terms are ≥ 0.
    - At the minimizing g the last term is negative in 98% of samples, but the first term alone covers it except in 0.2%.
  - *Rank-one dual* (`dualLP.py`). Using constraint instances (sᵀZt)² ≤ (Σg s²)(Σh t²), i.e. W ≥ Σ μ_k s_k²t_k²ᵀ, the bound reaches T₃ in no sample; the duality gap is up to 23%.
  - *Perturbation from rank one (proved pieces and a plan).* Normalize p = 1 and write Z = [[1, a],[b, ab + ε]].
    - **Rank-one case, proved by hand** (`pert.py`, `q0.py`). P|_{ε=0} = (1+a²)(1+b²)a³b³·[(y² + Ay + 1)(x − 1)² + (B + 2)·x·(y − 1)²], where x = X/b, y = Y/a, A = a² + a⁻² and B = b² + b⁻². This is manifestly ≥ 0, with its unique zero at x = y = 1.
    - At (X, Y) = (b, a), the first-order term P₁ vanishes, P₂ = ab(1+a²)(1+b²)(a²+b²) > 0, and P = ε²·R(ε) exactly (`pert2.py`). So the minimum drops only at O(ε²).
    - *The minimizer sits at the top singular pair* (`argmin.py`). Its median log-distance from (u₂/u₁, v₂/v₁) is 0.002, and the value there exceeds the minimum by about 4e−7·T₃. At that point g = h = σ₁·1 and Φ − T₃ = σ₂⁴(σ₁² − σ₂²) exactly.
    - *Second-order bound around the SV point* (`svbound.py`). The expansion Φ(L₀+Δ) = Φ(L₀) + g·Δ + Σ_τ w_τ(e^{α_τ·Δ} − 1 − α_τ·Δ) is exact in log-coordinates. Pairing ±α terms gives Φ ≥ Φ(L₀) − ¼gᵀH′⁻¹g, where H′ = Σ min(w₊, w₋)ααᵀ. So ¼gᵀH′⁻¹g ≤ σ₂⁴(σ₁² − σ₂²) is sufficient.
      - It holds in 90.5% of samples, with median slack 1e−3.
      - Near rank one it keeps a margin: need/gap ≤ 0.02 for ε down to 1e−4 (`checks.py`).
      - It fails near the orthant boundary, where a Z entry → 0 and one member of a ± pair vanishes.
    - *Triangular stratum (r = 0)* (`tri.py`, `checks.py`). P = q·P_t, and P_t/(XY) is a five-term posynomial in (X, Y) with exponents (1,0), (1,−1), (0,1), (0,−1), (−1,0), minus a constant N(p, q, s).
      - Pairwise AM–GM is not enough (it fails at p = s = 1, q → 0); the triple X/Y · Y · 1/X is needed.
      - P_t is strictly positive. It tends to 0 only at the corners p → 0 or s → 0, where the stratum meets the rank-one set.
    - *Structured Gram certificates* P = Σ_μ μ·fᵀQ_μf, with monomial multipliers μ and f ranging over a basis of the polynomials vanishing on the equality set (`gramZ*.py`): residual 64/96 with 7 Z-linear forms, 34/96 with X, Y multipliers added, 21/96 with 24 Z-quadratic forms. The rank-one decomposition is polynomial only after substituting s = qr/p, which explains the slow convergence.
    - *Plan for a (computer-assisted) proof.*
      1. Interior: the SV-point bound, made rigorous with interval arithmetic away from the boundary.
      2. Boundary strata (one zero entry): exact three-parameter posynomial inequalities, e.g. a GP-dual certificate using the triple circuit.
      3. Corners where the boundary meets the rank-one set: local expansion in two small parameters.

## Unified swap identity: sign(tr W' − tr W) = sign(μ − 4) (exploratory, unproved)

**Normal form.** Let A, B be hyperbolic with no common fixed point. Use the basis (attracting eigenvector of B, attracting eigenvector of A) and rescale each matrix:

    A = [[x, 0], [1, 1]],   B = [[1, S], [0, y]],   0 < x, y < 1.

- The sign of S is invariant under diagonal conjugation.
- Put c = (1−x)(1−y) and T = S − c. Then det(AB − BA) = −S·T, so μ − 4 has the sign of S·T.
- The three configurations are:

| Configuration | S | T |
|---|---|---|
| crossing (μ < 4) | > 0 | < 0 |
| co-parallel (μ > 4) | > 0 | > 0 |
| anti-parallel | < 0 | < 0 |

- Boundary cases: x = 1 or y = 1 gives the parabolic pairs (Gao's balanced class); T = 0 means μ = 4.

**Positive expansion.** For S > 0, tr W is a polynomial in S, x, y with nonnegative coefficients (path expansion along arcs; each arc from a B to an A carries a factor S).

**Conjecture (swap identity).** Let k' = k − e_i + e_{i+1} be the paper's balancing move, with D_s ≥ 1 for all s. Then

    tr W(k') − tr W(k) = S · T · Q,   Q ∈ N[S, x, y],

and Q = 0 exactly when W' is a rotation or reversal of W.

Consequence: for every pair with S > 0, each balancing swap changes the trace with the sign of μ − 4. Two results follow from one identity:
- crossing pairs: Christoffel words minimize the trace (the paper's main theorem);
- co-parallel pairs, including the parabolic boundary: Christoffel words maximize the trace (Jørgensen–Smith).

The second comes with monotonicity along every balancing swap, which is stronger than Jørgensen–Smith's statement. The gcd(m, n) = 1 chain argument (lem:exist / lem:word) carries over unchanged.

**Evidence.**
- `poc/ordering/unified/swap_identity_check.py 7 9`: all n ≤ 7, m ≤ 9. Result: 4618 moves with Q ∈ N[S, x, y]; 240 moves with Q = 0, all between equivalent words.
- `swap_identity_random.py`: 300 random moves with N up to 25. Result: 293 positive, 7 between equivalent words.
- `coparallel_termwise.py`: in the (T, x, y) form, every T^j coefficient of the trace is maximized by the balanced word.

**Structure found (toward a proof).**
- The pair has an anti-automorphism ι(V) = G Vᵀ G⁻¹ that fixes A and B, with G = [[x−1, 1], [1, (y−1)/S]].
  - det G = −T/S, so G is definite for crossing pairs and indefinite for co-parallel pairs.
  - For every matrix C, ι(C) K C = det(C) K, where K = AB − BA.
- Hence tr W' − tr W = Φ(Y, X̃), where:
  - W = X·AB·Y, and X̃ is X read outward from the cut;
  - Φ(U, V) = −tr(K U ι(V)) is antisymmetric;
  - Φ(CU, CV) = det(C) Φ(U, V), so common outward prefixes factor out with a positive weight.
- Small cases give products of traces:
  - Q(A^a B A^b B) = x^b [a−b−1]_x (via Cayley–Hamilton: Φ(B, A^r) = [r]_x · S·T);
  - Q = tr(AB), tr A · tr B, (1+y), ... for n = 3.
- Still missing: a recursion for Φ(BU, AV) under the D-domination condition, i.e. a matrix analogue of the paper's partial-reflection injection.

### Unified swap identity, continued: reductions (exploratory)

**1. Letter-subset expansion (proved).** Write each letter as a scalar plus a rank-one matrix:

    A = xI + e2·(1, 1−x),   B = yI + e1·(1−y, S).

Then tr W is a sum over subsets L of letters ("chosen" letters). The weight of a subset is a product of factors:
- each unchosen A gives x, each unchosen B gives y;
- each pair of consecutive chosen letters (cyclically) gives AA → 1−x, BB → 1−y, AB → 1, BA → S.

All weights are positive when S > 0 and 0 < x, y < 1, so this holds for both crossing and co-parallel pairs.

For the swap ...AB... → ...BA..., only subsets that choose both swapped letters can change. Comparing the cases of (previous chosen letter, next chosen letter) gives an exact identity:

    tr W' − tr W = T · [ G_BA(M) − S·G_AB(M) ],

Here M is the rest of the cycle read from just after the swapped pair around to just before it. G_st(M) is the sum of weights of the chosen-letter chains in M whose first chosen letter has type s and whose last has type t.
- Reversing the word gives S·G_AB(M) = G_BA(M^rev).
- So the conjecture reduces to a statement that does not depend on the regime: G_BA(M) ≥ G_BA(M^rev) when M satisfies the balancing (ballot) condition, with the difference equal to S·Q for some Q ∈ N[S,x,y].

**2. Pair and ballot form.** Read the swapped word outward from the cut as letter pairs (u_t, v_t). Classify each pair as:
- E: equal letters;
- g: (B, A);
- b: (A, B).

The balancing condition D_s ≥ 1 is a ballot condition: in every prefix, #g ≥ #b. Then M = u_1⋯u_s v_s⋯v_1 and Q(M) = (tr(MBA) − tr(MAB))/(S·T).

Facts:
- Q(C M C^rev) = det(C) Q(M) when C is a common outer prefix.
- Q(B A^n) = [n]_x.
- Q(BBAA) = (1+x)(1+y).
- Q(BABA) = tr AB.

**Frame lemma (numerical).** For every balanced pair sequence δ with s ≤ 4 and every test word Z (19 words):

    Q(U_δ Z V_δ^rev) − det(U_δ)·Q(Z) ∈ N[S,x,y]

(627/627 cases, `frame_lemma.py`). The analogous claim "Q(BZA) ≥ 0 for every Z" is false: Z = AABB gives a negative coefficient. So an inner block that unbalances the sequence has to be excluded.

**3. Co-parallel route via arc counts.** Model 1 uses A = [[1,0],[T,x]] and B = [[1,1],[0,y]], so all weights are positive when T > 0. In it,

    tr W = Σ_j T^j F_j(x, y),

where F_j sums x^α y^β over systems of j disjoint arcs. Each arc runs forward from a B to an A; α and β count the A's and B's strictly inside the arcs.

Numerical checks:
- Each δF_j is ≥ 0 on (0,1)² for every balancing swap (2359 cases, `termwise_swap.py`).
- Stronger counting lemma: for every j, i, l, the number N_j^≤(i,l) of j-arc systems with α ≤ i and β ≤ l never decreases under a balancing swap. This is 162000/162000 checks with n ≤ 6, m ≤ 8 (`arc_counts_monotone.py`).

The counting lemma implies δF_j ≥ 0, because F_j = (1−x)(1−y) Σ N_j^≤(i,l) x^i y^l. It would therefore prove the co-parallel swap lemma, and hence Jørgensen–Smith with monotonicity along every balancing swap.

Status of the counting lemma:
- j = 1: proved. N_1^≤(i,l) = Σ_b min(i+1, g_b), where g_b is the number of A's in the l+1 gaps after b. This is concave in g_b, so window majorization finishes it.
- j ≥ 2: open. The tried sufficient condition (2D Abel summation with upper-cumulative counts) fails, because marginal counts can increase. The lower-cumulative version above is the one that holds.
- Generating function: an arc covering the B-interval [t, t+β] contributes y^β (x^{G(t,β)} − x^{G(t,β+1)})/(1−x), where G is a window sum of the gap sequence. So F_j is a signed sum of x^{K_S} over unions of gap blocks, the same objects as in the paper's cut lemma.

### Unified swap identity: PROVED

See docs/unified-swap-proof.md. The proof uses the ballot form, the context functionals Q_r(Z) = Q(BʳZAʳ), and three explicit positive closed forms (E_A, E_B, gb). Verification scripts:
- poc/ordering/unified/proof_closed_forms.py (symbolic, general r);
- proof_assembly_check.py (assembly against direct computation, 60 random ballot words, odd and even lengths);
- basis_sign_classification.py.

The arc-count lemma for j ≥ 2 remains open but is no longer needed.

## Co-parallel mirror of the ergodic and staircase sections (proved)

See `docs/unified-ergodic-jsr.md`. For μ > 4 co-parallel pairs, Sturmian measures maximize the
Lyapunov exponent at each frequency (Theorem E, which also follows from Gao). The joint spectral
radius of {A, tB} is a complete devil's staircase with plateau log-length
q·log((z²−4)/(z²−μ)), the crossing formula in absolute value. Its failure set has Hausdorff
dimension 0. Two steps have short new proofs: strict concavity, via Lemma 2 (products stay
co-parallel) and Fricke, and the gcd > 1 reduction, via W^k A with n | k. Measure uniqueness and
gcd > 1 word uniqueness are cited (Gao / Jørgensen–Smith). Check:
`poc/ordering/unified/coparallel_staircase_check.py`.
Recorded false alarm: a 50-digit strict-concavity check "failed" at μ = 125; it was rounding
(relative gap 10⁻⁶²).

## Prior art found: O'Sullivan 2026 covers the plateau formula and complete locking for all μ

C. O'Sullivan, arXiv:2609.14149 (Sep 2026), handles Markov-type trees x²+y²+z²−xyz = D for all
real D. His encoding function Φ(k/n) = arccosh(m_{k/n}/2)/n is our L. It is convex for D < 4 and
concave for D > 4. The slope jump is n log((u²−D)/(u²−4)) (Prop 4.6), and the Hines identity holds
for all D (Thm 9.14). So `prop:kink` (1)–(3) are known as trace statements. The paper now says
so. Our additions in this area are the spectral-radius readings (lower radius for μ < 4, joint
radius for μ > 4, see `docs/unified-ergodic-jsr.md`), Hausdorff dimension 0, and everything about
comparing *all* words of a given composition (swap theorem, ergodic theorems), which O'Sullivan
does not touch. He only evaluates Christoffel words. Lesson recorded: the survey (run months
earlier) could not see a September 2026 paper; re-check arXiv before any submission.
