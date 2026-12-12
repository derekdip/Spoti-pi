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

### Attack on the transfer and split lemmas

**Status: not proved in general.** What is established:

**(a) Computer-assisted proof for all words of length ≤ 12** (`volume_lemmas_certificate.py`).
- vol(T_W) is the maximum of Guéritaud's volume functional V_W over the angle polytope P_W, and V_W is concave (Guéritaud–Futer 2006).
- Any feasible w₀ gives the lower bound V(w₀).
- Since P_W ⊂ [0, π/2]^N, concavity gives the upper bound V(w₀) + Σ_i max(g_i(0 − w₀ᵢ), g_i(π/2 − w₀ᵢ)), where g = ∇V(w₀).
- Bounds are evaluated in 40-digit arithmetic, though not interval arithmetic.
- Result: 1,086/1,086 transfers and 4,668/4,668 splits satisfy lower(W′) > upper(W). The bounds are within 1.3e-6 of the true volume, and the tightest gap is 0.0385.

**(b) Block linearization theorem (proved; checked against SnapPy, `block_linearization.py`).** In the complete structure, each non-hinge index j is a 4-valent edge.
- For an R-block, the edge equation is z′_{j−1}(z″_j)² z′_{j+1} = 1. Put a_j = z′_j = 1/(1 − z_j).
- For an L-block, the edge equation is z′_{j−1} z_j² z′_{j+1} = 1. Put a_j = 1 − z_j.
- Either way, a_{j+1} a_{j−1} = (a_j − 1)².
- With a_j = y_j², this is the Cassini identity y_{j+1}y_{j−1} = y_j² − 1. Its solutions are exactly y_j = sin(jθ_B + φ_B)/sin θ_B, which satisfy the *linear* recurrence y_{j+1} = t_B y_j − y_{j−1} with t_B = 2cos θ_B constant on the block.

So the hyperbolic structure inside a block is a power of the SL₂ matrix [[t_B, −1], [1, 0]]. That is two complex numbers per block, glued at the hinges. Moreover z_j = y_{j+1}y_{j−1}/y_j², so the high-valence edge equations telescope to block-end ratios. This mirrors the transfer-matrix structure of the trace problem. The block traces are complex: for example t ≈ 1.9707 + 0.0065i for an R¹⁶ block, tending to 2 as blocks lengthen.

**(c) Mechanism: Dehn filling.** Twisting a block k times is 1/k Dehn filling on a fixed manifold, the bundle with the twist curves drilled. Neumann–Zagier asymptotics then predict a per-block volume deficit of about C/k². Measured: (vol_∞ − vol)·k² settles near 16–18 in three different contexts. The deficit is convex in k, which drives the transfer lemma; splitting creates a new cusp-filling pair, which drives the split lemma. This is a heuristic explanation, not a proof: the constants depend on the context, and short blocks fall outside the asymptotic regime.

**(d) Failed route: frozen-hinge surgery.** Fix all hinge values of W's optimal structure, delete a tetrahedron in the long block P, insert one in the short block Q, and re-optimize only inside those two blocks. A proof along these lines would need a uniform bound: the minimum gain in a block of length q exceeding the maximum loss in a block of length q+2. This **fails** for short blocks. For q = 1 the gain ranges over [0.44, 1.11] across contexts, while the loss at p = 3 reaches 0.93. Even frozen insertion followed by deletion is lossy: gain(1) < loss(2). So any proof has to move the hinges, which means using global information.

### Open (exploratory)

1. Prove the transfer and split lemmas in general. The most promising route is to combine the block linearization (b) with the hinge equations, reducing the complete structure to 2 complex parameters per block, and then compare the volume as a function of block lengths. An alternative is a rigorous Neumann–Zagier/Futer–Kalfagianni–Purcell estimate for long blocks plus (a) for short ones.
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

Scripts: `poc/ordering/knots/jones_3braids.py` (Claims 1–3; runs in a few minutes), `poc/ordering/knots/volume_3braids.py` (small-size volume scan) `poc/ordering/knots/volume_moves.py` (lemmas, derived moves, counterexamples), `poc/ordering/knots/volume_lemmas_certificate.py` (proof for length ≤ 12) and `poc/ordering/knots/block_linearization.py`. The volume scripts need SnapPy (the certificate needs only numpy/scipy/mpmath).
