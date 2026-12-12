# q-deformed Christoffel ordering = a statement about circular fences

Status labels: **proved**, **verified** (exact symbolic / integer computation over the stated
range), **conjecture**. Scripts: `poc/ordering/qfence/`.

## Setting

Use the Morier-Genoud–Ovsienko q-deformed modular matrices L = [[q,0],[q,1]] (letter A) and
R = [[q,1],[0,1]] (letter B), and write tr_q(W) for the trace of a word W.

## 1. Fence model (proved)

**tr_q(W) is the rank-generating polynomial of the circular fence** whose N = |W| steps are read
from W, with A an up-step x_i < x_{i+1} and B a down-step x_i > x_{i+1}.

*Proof.* Encode an order ideal I by its indicator s ∈ {0,1}^N. An up-step forbids (s_i, s_{i+1}) = (0,1),
and a down-step forbids (1,0). With weight q^{s_i} per element, the one-step transfer matrices are
L and R (up to a harmless reordering of where the weight is attached). The trace sums over cyclic
states. ∎ `fence_trace_identity.py` matches all 13 test words exactly. This generalizes the known
case of Christoffel words (Oğuz, arXiv:2206.05517, Thm 7.3) to arbitrary words.

**Symmetries (proved).**
* tr_q(W) = tr_q(reverse W), because Lᵀ, Rᵀ have the same character as L, R.
* Reflecting the circle gives tr_q(W) = tr_q(reverse(swap W)), where swap exchanges A and B.
* Hence tr_q(swap W) = tr_q(W). This was also checked for all words with N ≤ 9, along with
  palindromicity.

## 2. The conjecture in fence language

> **Conjecture (q-Christoffel ordering).** Among circular fences with m up-steps and n down-steps,
> gcd(m, n) = 1, the Christoffel (most evenly spread) arrangement has, for **every** k, at least as
> many order ideals of size k as any other arrangement, and strictly more in total.

Equivalently, tr_q(C_{m,n}) − tr_q(W) ∈ ℕ[q] \ {0}. At q = 1 this is Jørgensen–Smith/Gao/our
theorem for the parabolic pair (R, L) with μ = 5. For real q > 0 it follows from the unified swap
theorem, since the pair is co-parallel with μ = q + 3 + 1/q. Coefficientwise positivity is stronger.

## 3. Reduction to our normal form (proved)

The MGO pair has the same character as the model-2 normal form at x = y = q, S = 1 − q + q², with
T = S − (1−q)² = q. Hence every swap difference equals q·S·Q(S, q, q), where Q ∈ ℕ[S, x, y] by the
unified swap theorem. The only possible negativity is the factor S = 1 − q + q².

**Lemma (proved).** (1 − q + q²)·[j]_q ∈ ℕ[q] for every j ≠ 1:
* j = 2i: it equals (1 + q³)·[i]_{q²};
* j odd ≥ 3: split off [3]_q, since (1 − q + q²)(1 + q + q²) = 1 + q² + q⁴.

For j = 1 it is 1 − q + q², which is not in ℕ[q].

## 4. Theorem for m ≤ 3 or n ≤ 3 (proved)

Gap notation: a cyclic word is A B^{g_1} A B^{g_2} … . A *gap move* takes one B from a gap of length
a to an adjacent gap of length b ≤ a − 2. Both identities below are proved symbolically, for all
gap lengths at once, in `swap_identities_symbolic.py` (with y^b etc. as free symbols):

* **two A's:** Δtr = S·T·y^b·[a−b−1]_y;
* **three A's, third gap k:** Δtr = S·T·y^b·[a−b−1]_y·tr(A·B^k).

Under q-specialization tr_q(A·B^k) = [k+2]_q, because that fence is a chain. So the gap move
changes tr_q by

* m = 2: q^{b+1}·(1 − q + q²)·[a−b−1]_q;
* m = 3: q^{b+1}·(1 − q + q²)·[a−b−1]_q·[k+2]_q.

**Theorem.** If m = 3 (any n), or n = 3 (any m), then tr_q(C) − tr_q(W) ∈ ℕ[q] \ {0} for every
non-Christoffel W. Here C is the Christoffel word, or its cube when 3 | n. If m = 2 or n = 2 with the
other count odd, the same holds. If the other count is even, the statement fails, and only for the
nearest word, by exactly q^{n/2}(q² − q + 1).

*Proof.*
* m = 3: any two of the three gaps are adjacent. While max − min ≥ 2, move a B from a largest gap
  to a smallest gap. The increment lies in ℕ[q] \ {0}: if a − b − 1 ≥ 2, apply the Lemma to
  [a−b−1]_q; if a − b − 1 = 1, use (1 − q + q²)[k+2]_q with k + 2 ≥ 2. The process ends at gaps
  differing by ≤ 1, which is the unique balanced necklace.
* m = 2: all words form one chain k → k+1 with j = n − 2k − 1. Every j is even when n is odd,
  so every step lies in ℕ[q]; when n is even the last step has j = 1.
* n ≤ 3 follows from swap symmetry (§1). ∎

## 5. General m (conjecture, with a proposed induction)

**Gap-move lemma (conjecture).** For a Christoffel pair (X, Y) (standard factorization in L, R) and
any word with ≥ 3 occurrences of the minority letter, every gap move strictly raises tr_q in ℕ[q].

Evidence:
* `gap_moves_level0.py`, level 0 with (X, Y) = (A, B): m = 4, 5, 6, n ≤ m + 7 coprime. About 6,300
  gap moves, **0 failures**. Every word reaches C by positive moves, and C − W ∈ ℕ[q] for all words.
* `gap_moves_derived_levels.py`, 12 Christoffel pairs at tree depth ≤ 2, both letters as minority:
  minority count 3 or 4 gives **0 failures** out of 99 moves per configuration; minority count 2
  gives exactly 6 failures each, the j = 1 analogue.

**Induction plan.** If the gaps differ by ≥ 2, apply a gap move. Otherwise the word lies in
{X = A B^g, Y = A B^{g+1}}*, and (X, Y) is the next Christoffel pair; recurse. Coprimality is
inherited down the tree. Two inputs are missing:
1. the gap-move lemma for minority count ≥ 4, which needs Q(S, q, q) beyond the closed forms;
2. the minority-2 step at derived levels with an odd count. This needs the basis-free m = 2
   formula Δ = (−det[X,Y])·(det Y)^b·h_{a−b−2}(Y), with −det[X,Y] = S·q^{|XY|−1} because
   [X, Y] is conjugate to [L, R]^{±1}. One then needs S·h_{j−1}(Y) ∈ ℕ[q] for j ≥ 2.

Here h_k(Y) = tr Sym^k(Y), which lies in ℕ[q]. A sufficient condition for S·P ∈ ℕ[q] is that no
coefficient of P exceeds the sum of its two neighbours.

## 6. Why it matters

* **Combinatorics:** a coefficientwise extremal property of circular fences, and hence of
  q-Markov-type numbers. It sits next to the unimodality of circular fences (Kantarcı Oğuz –
  Ravichandran) and q-Markov injectivity (Labbé–Lapointe).
* **Our theory:** the q-deformation turns the analytic inequality of the swap theorem into a
  counting statement. An injective proof of §5 would give the combinatorial meaning of Q.
