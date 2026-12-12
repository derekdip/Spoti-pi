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

## Why this bridge matters

* Cluster algebras from surfaces (Musiker–Schiffler–Williams; Çanakçı–Schiffler snake and band
  graphs) are an active area. Extremal and positivity statements about band elements and
  F-polynomials are exactly what that community studies, and our ordering theorem becomes one.
* The level-0 proof is a local formula plus an injection, i.e. a statement about the
  distributive lattice of good matchings. This is the native language there.
