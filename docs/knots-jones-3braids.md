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

* **Transfer lemma (holds for m+n ≤ 14; false from 16, see below).** Moving one letter from a block to any same-letter block at least 2 shorter strictly raises volume, wherever the two blocks sit.
* **Split lemma (holds for m+n ≤ 14; false from 15, see below).** Moving one letter out of a block of length ≥ 2 into the interior of an opposite-letter block of length ≥ 2 strictly raises volume.
* **Consequence (via the weaker descent property, verified to length 18).** Every volume maximizer has the minority letter isolated and all majority blocks of length ⌊n/m⌋ or ⌈n/m⌉. This is the balanced *multiset* of gaps, and it agrees with the Christoffel word on everything except the arrangement.
* **Mechanism.** Inside a long block the tetrahedra flatten, so per-letter volume decreases along the block (e.g. 0.96, 0.86, 0.57, 0.26, 0.17). This diminishing return drives both lemmas.

### Where it breaks: the arrangement

Write the gap sequence as a derived word over a = k, b = k+1 (`volume_moves.py derived 10`). Then:

* **k = 1:** every derived transfer and split raises volume (186 + 912 moves), so the balanced arrangement wins.
* **k = 2:** derived splits all raise volume, but 14 of 186 derived transfers lower it.
* **k = 3:** derived splits all raise volume, but *every* derived transfer (186/186) lowers it.

In words, the effective interaction between the rarer gap type changes from repulsive at k = 1 to attractive at larger k. The volume optimum then stops being the Christoffel arrangement. The trace and Jones orderings have no such sign change, because q-Christoffel dominance holds at every k.

### The transfer and split lemmas: true for short words, false in general

**Status update: both lemmas are false as stated.** Exhaustive search (`volume_moves.py exhaust N`) gives:

| length | transfers failing | splits failing |
|---|---|---|
| ≤ 14 | 0 (all hold) | 0 (all hold) |
| 15 | 0 / 7,054 | 24 / 26,660 |
| 16 | 2 / 15,510 | 108 / 57,552 |
| 18 | 150 / 72,922 | 794 / 262,688 |

* **Smallest split failure (length 15).** In blocks (L3, R2, L2, R3, L2, R3), moving an L out of an L2 and into an R2 (giving R1·L·R1) loses 0.067.
* **Smallest transfer failure (length 16).** In blocks (L3, R3, L2, R1, L1, R1, L2, R3), moving an L from the L3 to the L1, which sits between two R1 blocks, loses 0.0088.
* Random words of length 20–80 also fail. A length-20 transfer failure was certified independently by the functional bounds below.

The cause is **coupling between neighbouring blocks**: a block's marginal value depends strongly on how long the blocks around it are. Per-block convexity, the Dehn-filling C/k² picture, holds only when neighbours are comparable.

**What does hold (verified): the descent property.** Call a word *terminal* if the minority letter is isolated and the majority blocks differ in length by at most 1. Then every non-terminal word of length ≤ 18 has *some* transfer or split that strictly raises the volume. That is all 29,671 non-terminal words of lengths 14–18, and all shorter ones (`volume_moves.py descent N`). **Consequence (verified to length 18):** every volume maximizer is terminal, that is, it has the balanced *multiset* of gaps. The arrangement of the gaps is then decided by the derived-word effect above.

**Proved for small words (computer-assisted, `volume_lemmas_certificate.py`).** For all words of length ≤ 12, both lemmas hold:
- 1,086 transfers and 4,668 splits are certified with primal–dual bounds.
- vol(T_W) is the maximum of Guéritaud's concave functional V_W over the angle polytope P_W ⊂ [0, π/2]^N.
- Lower bound V(w₀); upper bound V(w₀) + Σ max(gᵢ(0 − w₀ᵢ), gᵢ(π/2 − w₀ᵢ)).
- Evaluated in 40-digit arithmetic. The bounds are within 1.3e-6 of the volume; the tightest gap is 0.0385.

### Block-parameter form of the complete structure

**The system (verified to 1e-13 on 35 words, `block_system.py`).** In each block, from hinge h₁ to hinge h₂, use v = z′ for R-blocks and v = 1/z′ for L-blocks. The N edge equations of the layered triangulation are:
- **interior:** v_{j−1} v_{j+1} = (v_j − 1)²
- **long edge (one per block):** v_{h₁−1} v_{h₂+1} = ∏_{j=h₁..h₂} (v_j/(v_j − 1))²

These are the 4-valent and (2k+4)-valent edges of Guéritaud's description.

**Linearization (proved from the system).** Put v_j = y_j². The interior equations are the Cassini identity, so y_j = sin(jθ_B + φ_B)/sin θ_B, with y_{j+1} = t_B y_j − y_{j−1} and t_B = 2cos θ_B constant on each block (`block_linearization.py`). This is the trace recurrence tr(γ^{m+1}δ) = tr γ · tr(γ^m δ) − tr(γ^{m−1}δ). So t_B is (up to normalization) the trace of the fiber curve fixed by the block's twists, and the y's are traces of its twisted neighbours. This is Jørgensen's picture of punctured-torus groups.

Extending each block's sequence one step past its ends (virtual values v̂), the long-edge equation telescopes to

    (v_{h₁−1} v̂_{h₁−1}) (v_{h₂+1} v̂_{h₂+1}) = v_{h₁} v_{h₂},

so the whole complete structure is 2 complex parameters per block plus local hinge conditions.

**Why this did not give a proof.** The block-parameter route was meant to turn the volume into a function of block lengths and compare lengths. The exhaustive search shows that the inequalities it would have to prove are false from length 15 on. The block coupling in the hinge conditions is genuinely decisive.

**Failed route (recorded): frozen-hinge surgery.** Fix the hinge values of W's optimal structure and re-optimize only inside the two changed blocks. This needs uniform per-block gain/loss bounds, which fail. For a length-1 block the gain ranges over [0.44, 1.11] across contexts, while deleting from a length-3 block can lose 0.93.

### Open (exploratory)

1. **Descent theorem.** Prove that every non-terminal word has an improving transfer or split (verified to length 18). Natural tools are the block-parameter system and a choice of move that adapts to the neighbouring blocks.
2. Find the correct context-dependent local lemma. Which transfers and splits are always improving? For example, moves whose source and target blocks have neighbours of comparable length.
3. Describe the true volume maximizer among terminal words (the derived-word arrangement, with its sign change between k = 1 and k = 3).

## Why this is a "nice piece of truth"

* It turns an abstract combinatorial ordering into a concrete statement about knots. **Spreading the crossings as evenly as possible maximizes the Jones polynomial coefficient by coefficient.** Hyperbolic volume shows the limits of this: evenness of block *lengths* still helps, but the best *arrangement* of the blocks is not always the balanced one (see above).
* The fence and band-graph proofs give a **positive** reason for the knot inequality: injections between order ideals, that is, between Kauffman states. They replace a numerical comparison.
* The gcd > 1 exceptions are sharp and explicit. Combined with the volume counterexamples, they show that "Jones-extremal" and "volume-extremal" are different notions. They agree for all words with m+n ≤ 14 and then separate.

## Open (labelled exploratory)

1. (Volume questions: see the open list in the volume section. Full volume maximality is refuted.)
2. Find a Kauffman-state (Thistlethwaite spanning-tree) proof of the Jones dominance. It should be the band-graph matching injection read on the Tait graph.
3. Alternating braids on 4 or more strands: is there a q-Christoffel analogue? Jones' formula no longer reduces to a single trace there.

Scripts: `poc/ordering/knots/jones_3braids.py` (Claims 1–3; runs in a few minutes), `poc/ordering/knots/volume_3braids.py` (small-size volume scan) `poc/ordering/knots/volume_moves.py` (lemmas, derived moves, counterexamples), `poc/ordering/knots/volume_lemmas_certificate.py` (proof for length ≤ 12) and `poc/ordering/knots/block_linearization.py`, `poc/ordering/knots/block_system.py`. The volume scripts need SnapPy (the certificate needs only numpy/scipy/mpmath).
