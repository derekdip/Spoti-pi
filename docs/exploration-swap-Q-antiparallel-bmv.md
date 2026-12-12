# Exploration: structure of Q, the anti-parallel regime, and a BMV use case

Status labels: **proved** (argument given here), **verified** (exact symbolic check over the stated
range, no proof), **observed** (floating-point statistics only). Scripts are in
`poc/ordering/explore/`.

## 1. Closed forms for the swap quotient Q in small cases (verified)

Normal form (model 2), unscaled: A = [[x,0],[1,1]], B = [[1,S],[0,y]], T = S − (1−x)(1−y),
[r]_y = 1 + y + … + y^{r−1}.

Write a cyclic word by its B-gaps between consecutive A's. Moving one B from a gap of length a to
the next gap, of length b with a > b + 1, changes the trace by S·T·Q, where:

* **Two A's** (`swap_Q_two_A.py`, n ≤ 7): Q = y^b·[a−b−1]_y. At (S,x,y) = (1,1,1) this counts the
  imbalance a − b − 1.
* **Three A's**, third gap of length k (`swap_Q_three_A_formula.py`, n ≤ 9, 210 swaps,
  0 mismatches):
  **Q = y^b·[a−b−1]_y · tr(A·B^k)**, where tr(A·B^k) = x + y^k + S·[k]_y.
* **Four or more A's:** there is no such product form. For example, Q for the gaps
  (0,0,1,2) → (1,0,1,1) is (x+1)(S+x+y), while for (0,1,0,2) → (1,1,0,1) it is S·x + S + x² + y.
  Q = tr(R·A·B^{a−1}·K·B^b)/(S·T) is linear in the matrix R of the rest of the word. Its
  individual coefficients carry a factor 1/T, so positivity only appears after the ballot
  decomposition, as in `docs/unified-swap-proof.md`. A counting model for Q in general is
  **open**.

## 2. Anti-parallel pairs (S < 0): no single extremal word (observed), with a partial explanation

`antiparallel_scan.py` and `antiparallel_kappa.py` use random anti-parallel pairs with coprime
compositions (m, n) ≤ 6, ranking words by |tr| (equivalently spectral radius, ignoring elliptic
products).

* Christoffel is the |tr|-maximizer in 69% of compositions and the minimizer in 61%.
* With κ = |tr AB| − ½ tr A tr B < 0, 96% of trials contain elliptic products, so there is no
  growth ordering.
* With κ > 0 there are no elliptic products. The balanced word is the maximum in all
  compositions for 81% of trials, and the clustered word is the minimum in 88%. Neither is a
  rule.
* Two guesses failed:
  * "Behaves like the positive-trace character (a, b, |tr AB|)" matched 0/29 crossing-type and
    553/783 co-parallel-type trials.
  * Sign of κ alone (above).
* **Reason (from §1):** for S < 0 the factor S·T is still > 0, but for three A's the sign of a
  balancing swap is sign tr(A·B^k) = sign(x + y^k + S·[k]_y). This changes sign as k grows. So
  different balancing moves push in different directions, depending on the lengths of the
  *other* gaps. This matches Laskawiec's description of this region as "wild".
* **Geometry:** (A, B) anti-parallel ⇔ (A, B⁻¹) co-parallel. Positive words in A, B are words in
  A and C⁻¹ for the co-parallel pair (A, C = B⁻¹). For tr AB ≤ −2 these are curves on a pair of
  pants that wind around two cuffs with opposite orientations; A·C⁻¹ is the figure-eight curve.
  Natural next question: the shortest curve on a pair of pants with prescribed winding numbers.

## 3. BMV use case: a per-word refined BMV bound for 2×2 matrices (proved + verified)

Hägele (arXiv:2611.00129, Oct 2026) studies A_{n,m}(A, B), the average trace over all words with
n A's and m B's, for positive semidefinite A, B. His inequality (E_{n,m}) is
A_{n,m}(A, B) ≥ Tr((A^{n/m}B)^m). He proves it for d ≤ 2, and remarks that a single-word
version fails in general, because of Hillar–Johnson words with negative trace for d ≥ 3.

**Proposition (d = 2; proved).** Let A, B be 2×2 positive semidefinite and k_1, …, k_m ≥ 0 real,
with mean s. Then Tr ∏_j (A^{k_j}B) ≥ Tr((A^s B)^m).

*Proof.* In an eigenbasis of A (eigenvalues a₁, a₂), expand over index paths
i ∈ {1,2}^m:
Tr ∏(A^{k_j}B) = Σ_i w(i) · a₁^{k(I)} · a₂^{Σk − k(I)}, where I = {j : i_j = 1} and k(I) = Σ_{j∈I} k_j.

The weight is w(i) = B₁₁^{|I|−r} · B₂₂^{m−|I|−r} · |B₁₂|^{2r} ≥ 0, where r is the number of
cyclic runs of I. So w depends only on (|I|, r). The set of index sets I with given (|I|, r) is
invariant under cyclic rotation. Hence the average of k(I) over that class is s·|I|. Since
t ↦ a₁ᵗ·a₂^{Σk−t} is convex, Jensen on each class gives a class sum at least its value at the
uniform exponent vector (s, …, s). That vector gives Tr((A^sB)^m). ∎

(This is Hägele's AM–GM argument, with averaging over cyclic rotations of the path instead of
over words.)

**Corollary (d = 2).** For every word W with n A's and m B's,

  Tr W ≥ Tr C_{n,m}(A, B) ≥ Tr((A^{n/m}B)^m),

with equality on the left only for rotations of the Christoffel word (paper, PD corollary;
non-commuting A, B). The middle term is the **exact** minimum over words. It strictly improves
the BMV-type bound whenever m ∤ n.

*Checks:*
* `bmv_christoffel.py`: Tr C ≥ Tr((A^{n/m}B)^m) in 256,000 random 2×2 positive definite cases
  (n, m ≤ 8), with 0 violations and minimum ratio 1 − 3·10⁻¹².
* `bmv_continuous.py`: the continuous Proposition in 20,000 cases, 0 violations.
* In 3,000 random 3×3 cases there were also 0 violations. Do not read anything into this: the
  3×3 statement must fail for Hillar–Johnson-type words, and random sampling simply misses them.

**Use:** in d = 2 this answers "which single word is smallest" in the refined BMV/Lieb–Thirring
setting, exactly. It is worth a remark in the paper's PD corollary, citing Hägele and Hillar–Johnson.

## Literature sweep (2024–2026, background agent)

* Nothing pre-empts the swap theorem, Sturmian minimizing measures, the lower-spectral-radius
  staircase, or homology minimality.
* Adjacent work:
  * Hägele 2611.00129 (BMV averages);
  * Cha–Lee 2603.19927 and Dinh 2605.17782 (BMV counterexamples and refinements, d ≥ 3);
  * Fernández–Ibáñez 2607.24844 (Christoffel words extremal for a Collatz functional, with no
    matrices);
  * Huang–Jenkinson–Xu–Zhang 2610.03619 (Sturmian rigidity; a possible route to the stability
    of Sturmian minimizers);
  * Gyoda and Banaian–Huang (k-Markov numbers; possible targets for the swap polynomial).

## 4. A q-deformed Christoffel ordering (observed; candidate bridge to q-rationals / q-Markov numbers)

The Morier-Genoud–Ovsienko matrices R_q = [[q,1],[0,1]] and L_q = [[q,0],[q,1]] (the q-deformed
modular group) form a co-parallel pair for every q > 0, with μ = q + 3 + 1/q. In our normal form
they are x = y = q, T = q and S = 1 − q + q².

**Conjecture (q-Jørgensen–Smith).** For gcd(m, n) = 1 and every word W with m L's and n R's,
tr_q(C_{m,n}) − tr_q(W) ∈ ℕ[q].

* `q_christoffel_ordering.py`: 1,267 words with m + n ≤ 13, **0 coprime failures**.
* For gcd > 1 the statement with the Christoffel power fails in 9 cases. Each failure is the single
  nearest word, with difference q^k(q² − q + 1).
* Individual balancing swaps are *not* all in ℕ[q] (22/368 fail, e.g. AABB → ABAB), so the
  conjecture is a global statement, not a swap-by-swap one.
* Our theorem gives positivity at every real q > 0. Coefficientwise positivity is strictly stronger,
  because S = 1 − q + q² has a negative coefficient.
* Literature check (one search): q-Markov numbers are q-traces of Christoffel words
  (Leclere–Morier-Genoud). The Labbé–Lapointe q-injectivity over balanced words, Oğuz's
  fence-poset model, and Evans et al. on perfect matchings all study Christoffel words *among
  themselves*. None found compares the Christoffel word with all words of the same composition.
* Proof route: Oğuz shows that the q-trace of a Christoffel word is the rank polynomial of a circular
  fence poset. A non-Christoffel word gives a different fence. The conjecture would then say that the
  balanced fence's rank polynomial dominates coefficientwise. That is an injection on order ideals,
  which would also be a combinatorial meaning for our Q.
