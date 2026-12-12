# Bridge to cluster algebras: band graphs of closed curves

Status labels: **proved**, **verified** (exhaustive computation over the stated range),
**conjecture**. Scripts: `poc/ordering/bandgraph/`.

## Dictionary

Read a cyclic word W in A, B as the turning sequence of a closed curve through an ideal
triangulation: A = left turn, B = right turn. A tile is one crossing of an arc, and letter i is the
turn made in the triangle between crossings i and i + 1.

The band graph has one square tile per crossing. Tile i + 1 is glued straight onto tile i when the
turn changes (W[i−1] ≠ W[i]) and around a corner when it repeats. This is the usual snake-graph
rule: a fan of equal turns gives a zigzag, alternating turns give a straight ladder. The last tile
is glued back to the first.

For the once-punctured torus, the three arcs and both triangles carry the same cyclic order of
sides. A left turn advances the arc label by +1 mod 3 and a right turn by −1. So a word closes up
on the torus exactly when

> N = m + n is even and m − n ≡ 0 (mod 3), i.e. **m ≡ n (mod 6)**.

This agrees with membership of the word's matrix in the commutator subgroup Γ′ of PSL₂(ℤ), which
is the fundamental group of the modular torus: the abelianization character sends R ↦ 1, L ↦ −1 in
ℤ/6.

## Result 1: good matchings = ideals of the circular fence (verified)

A tile *flips* when its matching uses two opposite sides and swaps them for the other two. For
every cyclic word with N = 3…12 (776 necklaces), `band_matchings_vs_fence_ideals.py` checks:

* **N even** (a bipartite band, the case of a genuine closed curve on the surface). There are
  tr(W)|_{q=1} + 2 perfect matchings. Exactly two of them admit no flip; these are the non-good
  matchings of Musiker–Schiffler–Williams. The remaining *good* matchings form one distributive
  lattice. The set of tiles flipped to reach a good matching from the bottom one is exactly an
  order ideal of the circular fence of W, and every ideal occurs once.
* **N odd** (the closing gluing has a half-twist, so the band is not on the torus). All perfect
  matchings are good, with the same bijection.

Hence

> **tr_q(W) = Σ_{good matchings P} q^{height(P)}**,

which is the F-polynomial of the band graph with every y_i set to q (and x = 1). This is the
expected dictionary; we did not compute the MSW band graph from an explicit triangulation, but
the arc-label monodromy and the matching counts are consistent with it.

## Result 2: what our theorems say in cluster language

For curves with the same numbers of left and right turns, the Christoffel curve has the most good
matchings at every height. Proved status is inherited from `q-christoffel-fences.md`:

* **proved** for m ≤ 3 or n ≤ 3;
* **proved** for the level-0 balancing moves for any m ≥ 3, via the endpoint injection;
* **verified** for m + n ≤ 13 and in the ranges below; open in general.

At q = 1 this is the statement that the Christoffel curve maximizes the number of good matchings,
i.e. the band element at x = 1 (our earlier trace theorem).

The closing condition m ≡ n (mod 6) together with gcd(m, n) = 1 picks out, for example, (5, 11),
(7, 13) and (1, 7). Christoffel words in L, R are generally **not** simple curves on the torus.
Simple curves correspond to Christoffel words in LR and L²R², which is the Cohn–Markov family.
So this is an extremal property of a different family of curves.

## Result 3: a sharper conjecture with principal coefficients (new, verified)

Give each tile the variable y_a of the arc it crosses, and let F_W(y₀, y₁, y₂) be the multigraded
sum over good matchings. `principal_coefficient_ordering.py` finds:

| (m, n) | other words | same arc-crossing counts as C | dominated by F_C (up to relabelling arcs) |
|---|---|---|---|
| (5, 11), (11, 5) | 272 each | 109 | **109 / 109** |
| (7, 13), (13, 7) | 3,875 each | 1,274 | **1,274 / 1,274** |

Words with different crossing counts cannot be dominated: their top monomials differ. The
Christoffel curve crosses the three arcs as evenly as possible, e.g. (5, 5, 6) and (6, 7, 7).

> **Conjecture (principal-coefficient ordering).** Among closed curves on the punctured torus with
> the same numbers of left and right turns and the same number of crossings with each arc, the
> Christoffel curve's F-polynomial dominates every other one coefficientwise in ℕ[y₀, y₁, y₂],
> up to relabelling the arcs.

The proof in `q-christoffel-fences.md` §5.1 uses a single variable q. Extending the local formula
to three variables is the natural next step.

## Result 4: more evidence, and the coprimality condition disappears (verified)

`arc_labelled_more_cases.py` runs further cases. When gcd(m, n) = g > 1, C is the g-th power of
the primitive Christoffel word. Every word crossing the arcs as often as C is dominated:

| (m, n) | gcd | same arc counts as C | dominated |
|---|---|---|---|
| (5, 17) | 1 | 461 | **461** |
| (5, 23) | 1 | 1,331 | **1,331** |
| (2, 8), (8, 2) | 2 | 1 | **1** |
| (3, 9), (9, 3) | 3 | 4 | **4** |
| (4, 10) | 2 | 15 | **15** |
| (4, 16) | 4 | 9 | **9** |
| (6, 12), (12, 6) | 6 | 148 | **148** |

In one variable, the ordering is known to **fail** when gcd > 1, at the single nearest word, by
q^k(q² − q + 1) (see `q-christoffel-fences.md`). `arc_labelled_gcd_failures.py` finds that each
such failing word crosses the arcs a different number of times from C. Checked cases: (2, 8),
(4, 10), (8, 14), plus (3, 9), (4, 16), (6, 12), which have no failures. So the one-variable
failures sit exactly outside the comparison the arc-labelled conjecture makes. This suggests the
arc labels are the right refinement:

> **Conjecture (updated).** Drop gcd(m, n) = 1 and let C be the balanced word (a power of a
> Christoffel word). The principal-coefficient ordering of Result 3 still holds.

## Result 5: why the level-0 proof does not transfer directly, and what does (exploratory)

* **Obstruction (proved, elementary).** A gap move swaps BA → AB at one place. That changes the
  arc label of exactly one tile, from ℓ to ℓ − 1 (mod 3), and leaves all others alone. So every
  single move changes the arc-crossing counts. The class "same counts as C" is not closed under the
  moves of the one-variable proof, and that local formula cannot be reused as is.
* **Composite steps (verified on the (5, 11) class, 110 words; `arc_labelled_steps.py`).**
  * Composites of two adjacent swaps that return to the same counts are **not enough**: 10 words
    have no dominating neighbour, and only 92 of 110 words reach C.
  * Composites of up to **three** swaps suffice: every word has a dominating step, and all
    110 words reach C by dominating steps.
  * An inductive proof would therefore need a local formula for a three-swap move, the
    multigraded analogue of §5.1.

## Result 6: other surfaces (verified; exploratory)

The band graph's *shape* depends only on the left/right turn sequence. So does its height
polynomial tr_q(W) (Result 1). The surface decides two things: which turn sequences close up into
curves, and which arc each tile is labelled with. Hence:

* **The one-variable ordering is surface-independent.** On every triangulated surface (no
  self-folded triangles), among closed curves with the same numbers of left and right turns, the
  balanced curve has the most good matchings at every height. This holds wherever that curve
  exists, with exactly the proved/verified status of `q-christoffel-fences.md`. The check confirms
  it: on the thrice-punctured sphere the q-version held in every compared pair.
* **The arc-labelled refinement is surface-dependent.** `surfaces_scan.py` and
  `surfaces_targeted.py` model a triangulation as triangles with a ccw order of sides, and closed
  curves as non-backtracking walks. They compare every word against the balanced word, at equal
  turn counts and equal arc-crossing counts:

| surface | which balanced curves close | arc-labelled comparisons (N = 15…18) |
|---|---|---|
| once-punctured torus | coprime ones when m ≡ n (mod 6), and powers | 1,308 coprime + 1,920 gcd>1: **all dominated** |
| four-punctured sphere | **no coprime ones** for N ≤ 40; powers only | 912 (gcd > 1): **all dominated** |
| thrice-punctured sphere | **no coprime ones** for N ≤ 40; powers only | 2,646 dominated, **324 not** (all gcd > 1) |
| annulus (one marked point per boundary) | only the core curve and its powers; nothing to compare | n/a |

* **The pants failures are genuine but simple.** Take C = (ABB)⁴ with arcs abcbacabcbac, against
  W = ABABBABBBABB with arcs abcabacbcbac. Both cross each arc 4 times, and C has the larger total
  (194 vs 178).
  * But W has a valley, i.e. a one-element ideal, on arc c, while every valley of C lies on arc a
    or b. The coefficient of y_c is 1 for W and 0 for C.
  * In general, the lowest-degree terms record which arcs the valleys sit on. Dominance therefore
    forces C's valley labels to dominate W's. On the pants, which reverses orientation between its
    two triangles, this can fail.
  * The q-version is unaffected throughout (`surfaces_pants_failures.py`).
* **Reading.** The ordering of band-graph F-polynomials by turn counts is a general cluster
  phenomenon in one variable. The finer arc-labelled ordering held on the torus and the
  four-punctured sphere (within the ranges tested) and fails on the pair of pants. It is not
  universal.

## Result 7: the triple-move lemma on the torus (proved, computer-assisted, exact)

**Arc counts and moves.** A single gap move shifts one tile's arc label by −1. Moving **three** B's
together shifts three consecutive labels ℓ, ℓ−1, ℓ−2 cyclically, so arc-crossing counts are
preserved. This is the natural count-preserving move.

**Lemma.** On the once-punctured torus, take a cyclic word A B^a A B^b A·R with at least three A's
and a − b ≥ 6. Then the triple move to A B^{a−3} A B^{b+3} A·R raises the arc-labelled F-polynomial
in ℕ[y₀, y₁, y₂] \ {0}. This holds for every rest R and every starting arc.

*Proof.*
* With labelled transfer matrices diag(1, y_ℓ)·K_letter, the change is tr(E·P). Here P, the rest's
  matrix, has entries in ℕ[y] and a positive diagonal, and E = H_new − H_old is a 2×2 head matrix.
* It suffices that every entry of E lies in ℕ[y] (plus a nonzero diagonal entry, for strictness).
* Write b = 3β + r_b and a − b − 6 = 3δ + r_j. A full period of three B-steps is
  T = [[1, s], [0, π]] with π = y₀y₁y₂, so Tᵏ is affine in πᵏ.
* Each entry therefore lies in span{π^{uβ+vδ}: u ≤ 2, v ≤ 1}. Matching on the grid {0,1,2}² shows
  it is in fact bilinear, so
  f(β, δ) = Σ (coefficients) × {π^β, [β]_π} ⊗ {1, [δ]_π},
  with the four coefficients read off from β, δ ∈ {0, 1}.
* All 27 residue/label cases × 4 entries have all four coefficients in ℕ[y]. ∎
* `triple_move_lemma.py` runs the certificate and an exact end-to-end check on random closing words.

The condition a − b ≥ 6 means the move does not overshoot (a − 3 ≥ b + 3). It is the analogue of
b ≤ a − 2 for single moves. Unlike §5.1 of `q-christoffel-fences.md`, no endpoint lemma is needed,
because the matrix is already entrywise positive.

**What it does and does not finish (verified).** Triple moves bring every word to one whose
adjacent B-gaps differ by at most 5. That still leaves many words:

| class | size | left after triple moves |
|---|---|---|
| (5, 11) | 110 | 58 |
| (7, 13) | 1,275 | 714 |
| (5, 17) | 462 | 104 |
| (5, 23) | 1,332 | 119 |

Triple moves also preserve each gap's residue mod 3. So closing the gap needs count-preserving
moves that change residues. Examples are triple moves with a − b ∈ {4, 5}, which dominate in most
but not all observed cases, and three single moves at different places. This is the remaining
step toward the arc-labelled conjecture.

## Result 8: pinch and spread moves (proved, computer-assisted, exact)

Write B-gaps L, M, R for three consecutive gaps.

| move | change | counts preserved iff | dominance condition |
|---|---|---|---|
| **pinch** | (L, M, R) → (L−1, M+2, R−1) | M ≡ 0 (mod 3) | L, R ≥ M + 2 |
| **spread** | (L, M, R) → (L+1, M−2, R+1) | M ≡ 2 (mod 3) | L, R ≤ M − 2 |

The counts condition was checked exhaustively. For pinch, the arc labels of the two A-tiles beside
the middle gap are ℓ and ℓ + 1 − M, and they swap exactly when M ≡ 0.

**Pinch (proved).**
* Under the condition, every entry of the head-difference matrix E is in ℕ[y], so F rises for
  **every** rest, with one exception: L = R = M + 2 with M ≥ 3.
* In that tight case, the entries of B·E·B are in ℕ[y], so the lemma holds whenever both gaps just
  outside the window are nonempty. If one of them is empty, some entries of l·E·f are negative, so
  that sub-case is open. It is the analogue of the j = 0 case in the one-variable proof.
* The certificate: each entry is a polynomial in π^μ of degree ≤ 3 and in π^λ, π^ρ of degree ≤ 1. It
  is written in a positive basis, either π^{e_k x}·[x choose k]_π or pure exponentials Σ c_j π^{j·x}
  with c_j ∈ ℕ[y]. This is checked on a grid larger than the degree bound, across 16 parameter
  families covering all lengths (`local_moves_certificate.py pinch`, 192/192 entries).

**Spread.**
* E has nonnegative entries in every tested case (M ≤ 17, all L, R ≤ M − 2, all labels), with no
  tight-case exception.
* The all-lengths certificate for spread did **not** close. The pure exponential-fit ansatz failed uniformly (every subfamily, including the trivial ones), which points to the ansatz or its parametrization rather than to a negative entry: no negative entry was ever observed for M ≤ 17. Spread therefore stays at "verified, not certified". This is a recorded failed route.

**Coverage (verified).** Triple, pinch and spread moves are not yet a complete set.
* On the (5, 11) class, they reach the Christoffel word from only 19 of 110 words.
* On every class tested, the only word with gaps in {g, g + 1} is C itself, and dominating moves
  supported on four consecutive gaps that move at most three B's reach C from every word (verified
  on (5, 11), (7, 13), (5, 17)).
* The extra moves the search uses most are: triple moves that overshoot (a − b < 6), triple moves
  over an intermediate gap (−3, 0, 3) or (−3, 0, 0, 3), and the four-gap move (−1, 1, 1, −1).
* Certifying a short list of these, with conditions, by the same method would complete the
  arc-labelled conjecture on the torus.

## Why this bridge matters

* Cluster algebras from surfaces (Musiker–Schiffler–Williams; Çanakçı–Schiffler snake and band
  graphs) are an active area. Extremal and positivity statements about band elements and
  F-polynomials are exactly what that community studies, and our ordering theorem becomes one.
* The level-0 proof is a local formula plus an injection, i.e. a statement about the
  distributive lattice of good matchings. This is the native language there.
