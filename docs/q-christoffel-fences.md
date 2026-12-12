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

## 5. General m: level 0 proved, derived levels reduced to finite checks

### 5.1 Level-0 gap-move theorem (proved)

**Theorem.** Take a cyclic word A B^a A B^b A B^{g_3} … A B^{g_m} with **m ≥ 3** A's and b ≤ a − 2,
and put j = a − b − 2 ≥ 0. Moving one B from the gap of length a to the adjacent gap of length b
changes tr_q by an element of ℕ[q] \ {0}. Moves to the left-hand neighbour follow by reversal
(§1).

*Proof.* Cut the circular fence at the moved element. What remains is:
* a chain of a elements hanging off one end of the path fence O, read from the steps
  B^{g_3} A B^{g_4} … A B^{g_m};
* a chain of b + 1 elements hanging off the other end of O.

O is nonempty because m ≥ 3. Let w and z be the two ends of O. Write G_{zw} for the
q-counted order ideals of O with z, w in or out (0 = out, 1 = in), so G_{11} ≠ 0.

The moved element turns from a valley into a peak. Summing over the states of its two neighbours
gives the **local formula**

> Δ = q^{b+1}·[ (1 − q + q[j]_q)·G_{00} + (1 + q²[j]_q)·(G_{01} + G_{10}) + (1 + q² + q³[j]_q)·G_{11} ].

* If j ≥ 1, every coefficient is in ℕ[q], and we are done.
* If j = 0, the bracket is G(O) − q·G_{00}(O) + q²·G_{11}(O), where G = ΣG_{zw} counts all ideals of
  O. It is in ℕ[q] by the endpoint lemma below, and it is nonzero because of the G_{11} term. ∎

**Endpoint lemma.** For every nonempty path fence O, q·G_{00}(O) ≤ G(O) coefficientwise. Here
G_{00}(O) counts the ideals that avoid both ends.

*Proof (an injection that raises size by one).*
* If an end of O is minimal (below its neighbour, or O is a single element), adding that end to
  an ideal that avoids both ends gives a valid ideal, one element larger. This is injective.
* Otherwise both ends w, z are maximal, so |O| ≥ 3. Let O' = O minus {w, z}, with ends w', z'.
  The ideals of O avoiding w and z are exactly the ideals of O'. Split them by type:
  * contains w': add w;
  * avoids w' but contains z': add z;
  * avoids both: by induction on |O|, q·G_{00}(O') ≤ G(O'), and G(O') counts the ideals of O
    that avoid w and z.
* The three images are disjoint (they contain w; contain z but not w; contain neither). ∎

So the only obstruction at level 0 is the case **m = 2**. There O is empty, the lemma would
read q ≤ 1, and this is exactly the j = 1 failure of §4.

Checks are in `gap_move_level0_proof.py`:
* the local formula, symbolically in q^a and q^b;
* the endpoint lemma on all 1,023 path fences with ≤ 10 elements;
* the local formula against direct traces for 1,181 moves (m = 3…5, n ≤ 10), each with
  Δ ∈ ℕ[q] \ {0}.

**Corollary (proved).** By swap symmetry, assume A is the minority letter, with m ≥ 3. Every word
can then be raised coefficientwise, by positive gap moves, to a word in {X, Y}* with
X = A B^g, Y = A B^{g+1}, g ≥ 1. So the conjecture reduces to words built from the next
Christoffel pair.

### 5.2 Derived levels (verified on a range; proof open)

At a derived level the word is U V^a U V^b U·P over a Christoffel pair, where U is the separator
letter and P is the rest. A gap move changes tr_q by tr(E·P), with
E = M(U V^{a−1} U V^{b+1} U) − M(U V^a U V^b U):
* if P is empty, this is tr E;
* otherwise P = f·P″·l, with f and l single letters and P″ a product of L, R. Then it suffices that
  the 2×2 matrix l·E·f has entries in ℕ[q] and a nonzero diagonal entry.

We may also rotate the pair simultaneously (X, Y) = (cX′, cY′) → (X′c, Y′c), because the cyclic
word does not change. With the best rotation, this crude test passes for **every** pair with
|X|, |Y| ≥ 2 up to tree depth 5, both choices of separator, all 2 ≤ a ≤ 12 (104/104 cases;
`gap_moves_derived_certificate.py`).

It fails only for the pairs (A, A^kB) and (AB^k, B) with the single letter as separator. Those
never occur, because after §5.1 the letters have length ≥ 2.

For minority count 2 (the odd-count step), the basis-free formula
Δ = S·q^{|XY|−1}·(det Y)^b·h_{a−b−2}(Y) needs S·h_k(Y) ∈ ℕ[q] for k ≥ 1. This holds for all
65 letters up to depth 6 and 1 ≤ k ≤ 9.

**What is still open (stated precisely).**
1. The crude test for **all** gap lengths a, not just a ≤ 12. Here
   E = U V^b·V^{j+1}[U, V]·V^b U is two-sided in b. One-sided certificates such as V²[U,V]V ≥ 0
   fail (scratch experiments, not committed).
2. S·h_k(Y) ∈ ℕ[q] for all Christoffel letters Y and all k ≥ 1.

The full conjecture follows from 1 and 2 by the induction down the Christoffel tree.

Earlier evidence (kept): `gap_moves_level0.py` (about 6,300 level-0 moves, 0 failures) and
`gap_moves_derived_levels.py` (minority count 3–4: 0 failures; minority count 2: exactly the
j = 1 failures).

## 6. Why it matters

* **Combinatorics:** a coefficientwise extremal property of circular fences, and hence of
  q-Markov-type numbers. It sits next to the unimodality of circular fences (Kantarcı Oğuz –
  Ravichandran) and q-Markov injectivity (Labbé–Lapointe).
* **Our theory:** the q-deformation turns the analytic inequality of the swap theorem into a
  counting statement. An injective proof of §5 would give the combinatorial meaning of Q.
