# Bridge to knot theory: q-Christoffel = Jones polynomials of alternating 3-braids

Status labels follow the repo convention. **Proved** means proved here or classical. **Verified** means an exhaustive computer check in the stated range. **Observed** means a computed pattern with no proof.

## The dictionary (proved)

Send the letters to braid generators on three strands:

    A -> sigma2^{-1}    B -> sigma1

Every word W in A, B then becomes an **alternating 3-braid**, and its closure is an alternating knot or link. Conversely, every closed alternating 3-braid arises this way.

**Identity.** With the reduced Burau representation (sigma1 -> [[-t,1],[0,1]], sigma2 -> [[1,0],[t,-t]]):

    q^m * tr Burau(W) |_{t = -q}  =  tr_q(W)        (m = number of A's)

Here tr_q(W) is the q-trace from `q-christoffel-fences.md`, which is the rank polynomial of the circular fence. The identity was checked symbolically for all 510 words of length at most 8. It is immediate from the matrices: at t = −q, Burau(sigma1) = [[q,1],[0,1]] = R_q exactly, and Burau(sigma2^{-1}) = [[1,0],[1,1/q]] = q^{-1} L_q.

**Jones' 3-braid formula** (Jones 1987): V(closure of beta) = (-sqrt t)^{e(beta)} (t + 1/t + tr Burau(beta)), where e is the exponent sum. We checked it on the trefoil, T(3,4), the unknot and the figure-eight knot.

**Consequence (proved).** Fix m and n. Then e = n − m, and the term t + 1/t are the same for every word in the class. So

    V_C(t) − V_W(t) = ± t^{shift} · (tr_q C − tr_q W)(−t).

Coefficientwise dominance of tr_q is therefore *the same statement* as "every Jones coefficient of the balanced braid is at least as large in absolute value". The sign pattern alternates, as it must for alternating links.

## What the q-Christoffel results say about knots

**Statement.** Among closed alternating 3-braids with m negative and n positive crossings, where gcd(m, n) = 1, the balanced (Christoffel) braid has the largest Jones coefficients in absolute value, every one of them.

Status (inherited from `q-christoffel-fences.md`):
* **Proved** when min(m, n) ≤ 3.
* Level-0 gap moves are proved for every length.
* **Verified** for m + n ≤ 14: 1,338/1,338 coprime comparisons. Over all 2,496 comparisons, Jones dominance and tr_q dominance agree word by word.

**gcd(m, n) > 1.** Here the statement fails, in 17 of the 1,158 comparisons. Every failure is a tr_q failure, and the loser is always a nearest neighbour of C (one letter shifted). The smallest case is (σ1σ2^{-1})^2, the figure-eight knot. It loses the t^0 coefficient (1 vs 2) to σ2^{-2}σ1^{2}, a three-component link.

**Determinant (verified).** det = |V(−1)|, which is the sum of the |coefficients| for an alternating link. It counts spanning trees of the Tait graph. The balanced braid has *strictly* the largest determinant in all 2,496 comparisons, including gcd > 1. At q = 1 this is the classical extremal-continuant / Markov-type fact. The Jones statement is its coefficientwise refinement.

## Volume: the balanced braid is *not* always the most hyperbolic (refuted)

**First observation (small sizes only).** We used SnapPy (`volume_3braids.py`) to compare hyperbolic volumes. The balanced braid had the largest volume in all 3,114 comparisons with 4 ≤ m+n ≤ 14. This included gcd > 1, and strictness was checked at m+n = 13, 14. The same held for the punctured-torus bundles T_W (SnapPy `b++W`, monodromy W with A → L, B → R): 2,496/2,496, strict.

**It fails for longer words.** Run `volume_moves.py counter`, which uses high precision and positively oriented triangulations:

| (m, n) | balanced gaps | winning gaps | bundle gain | knot/link gain |
|---|---|---|---|---|
| (4, 22) | 5,6,5,6 | 5,5,6,6 | 2.1e-5 | 3.0e-4 |
| (6, 20) | 3,3,4,3,3,4 | 3,3,3,4,3,4 | 6.0e-6 | 7.4e-5 |
| (7, 23) | 3,3,3,4,3,3,4 | 3,3,3,3,4,3,4 | 1.5e-5 | 8.0e-5 |
| (7, 26) | 3,4,4,3,4,4,4 | 3,4,3,4,4,4,4 | 3.6e-5 | 1.1e-4 |

These are the smallest failures found in a search over words with isolated A's and gaps in {k, k+1}, for m+n ≤ 30. The coprime case first fails at (7, 23). The margins are tiny, about 1e-5 relative, which is why sizes up to 14 looked clean. **The Jones statement is unaffected.** It is exact algebra, and Jones extremality and volume extremality are genuinely different notions.

### What survives (verified, bundles T_W)

We use the Guéritaud–Futer canonical triangulation: one tetrahedron per adjacent letter pair, angles linear in pleating parameters w_i, and volume equal to the maximum of the sum of Lobachevsky functions over the angle polytope. The script reproduces SnapPy's volumes (`volume_moves.py gueritaud`). The functional depends only on the cyclic sequence of block lengths.

* **Transfer lemma (verified, m+n ≤ 13: 3,692/3,692).** Moving one letter from a block to any same-letter block at least 2 shorter strictly raises volume, wherever the two blocks sit.
* **Split lemma (verified, m+n ≤ 12: 4,668/4,668).** Moving one letter out of a block of length ≥ 2 into the interior of an opposite-letter block of length ≥ 2 strictly raises volume.
* **Consequence (conditional on the two lemmas).** Every volume maximizer has the minority letter isolated and all majority blocks of length ⌊n/m⌋ or ⌈n/m⌉. This is the balanced *multiset* of gaps, and it agrees with the Christoffel word on everything except the arrangement.
* **Mechanism.** Inside a long block the tetrahedra flatten, so per-letter volume decreases along the block (e.g. 0.96, 0.86, 0.57, 0.26, 0.17). This diminishing return drives both lemmas.

### Where it breaks: the arrangement

Write the gap sequence as a derived word over a = k, b = k+1 (`volume_moves.py derived 10`). Then:

* **k = 1:** every derived transfer and split raises volume (186 + 912 moves), so the balanced arrangement wins.
* **k = 2:** derived splits all raise volume, but 14 of 186 derived transfers lower it.
* **k = 3:** derived splits all raise volume, but *every* derived transfer (186/186) lowers it.

In words, the effective interaction between the rarer gap type changes from repulsive at k = 1 to attractive at larger k. The volume optimum then stops being the Christoffel arrangement. The trace and Jones orderings have no such sign change, because q-Christoffel dominance holds at every k.

### Open (exploratory)

1. Prove the transfer and split lemmas from the angle-structure functional. The natural route is an explicit map from the angle polytope of W to that of W' that does not decrease the functional; the volume, as the maximum, then compares directly.
2. Describe the true volume maximizer among balanced-multiset arrangements. Does it have a recursive (renormalization) description with a k-dependent rule?
3. Explain the sign change of the interaction between k = 1 and k = 3.

## Why this is a "nice piece of truth"

* It turns an abstract combinatorial ordering into a concrete statement about knots. **Spreading the crossings as evenly as possible maximizes the Jones polynomial coefficient by coefficient.** Hyperbolic volume shows the limits of this: evenness of block *lengths* still helps, but the best *arrangement* of the blocks is not always the balanced one (see above).
* The fence and band-graph proofs give a **positive** reason for the knot inequality: injections between order ideals, that is, between Kauffman states. They replace a numerical comparison.
* The gcd > 1 exceptions are sharp and explicit. Combined with the volume counterexamples, they show that "Jones-extremal" and "volume-extremal" are different notions. They agree for all words with m+n ≤ 14 and then separate.

## Open (labelled exploratory)

1. (Volume questions: see the open list in the volume section. Full volume maximality is refuted.)
2. Find a Kauffman-state (Thistlethwaite spanning-tree) proof of the Jones dominance. It should be the band-graph matching injection read on the Tait graph.
3. Alternating braids on 4 or more strands: is there a q-Christoffel analogue? Jones' formula no longer reduces to a single trace there.

Scripts: `poc/ordering/knots/jones_3braids.py` (Claims 1–3; runs in a few minutes), `poc/ordering/knots/volume_3braids.py` (small-size volume scan) and `poc/ordering/knots/volume_moves.py` (lemmas, derived moves, counterexamples). The volume scripts need SnapPy.
