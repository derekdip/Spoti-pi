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

## Observed: the balanced braid is also the most hyperbolic

We used SnapPy (`poc/ordering/knots/volume_3braids.py`) to compute the hyperbolic volume of every closed alternating 3-braid in each class.

* **Observed.** The balanced braid has the largest volume in **all 3,114 comparisons** for 4 ≤ m+n ≤ 14, for gcd = 1 and gcd > 1 alike.
* Strictness was checked for m+n = 13, 14 (2,403/2,403).

Unlike the Jones statement, this has **no gcd exception**. For m = n the maximizer is the Turk's head / weaving link (σ1σ2^{-1})^n. Champanerkar–Kofman–Purcell showed these links have asymptotically maximal volume density (v_oct per crossing). Our observation is a finite-length, fixed-letter-count version, extended to all ratios m:n.

Known results bound the volume of 3-braids in terms of the number of syllables (twist regions); see Futer–Kalfagianni–Purcell. But syllable count does not single out the balanced word: for m < n, every word without AA has the maximal 2m syllables. So the observed extremality is finer than those bounds. We have not found it in the literature, but we make **no novelty claim**.

## Why this is a "nice piece of truth"

* It turns an abstract combinatorial ordering into a concrete statement about knots. **Spreading the crossings as evenly as possible maximizes the Jones polynomial coefficient by coefficient.** It appears to maximize the hyperbolic volume as well.
* The fence and band-graph proofs give a **positive** reason for the knot inequality: injections between order ideals, that is, between Kauffman states. They replace a numerical comparison.
* The gcd > 1 exceptions are sharp and explicit. They show that "Jones-extremal" and "volume-extremal" are different notions, even though they agree whenever gcd = 1.

## Open (labelled exploratory)

1. Prove volume maximality. A possible route goes through the Futer–Kalfagianni–Purcell decomposition of 3-braid complements into Farey/ideal tetrahedra, comparing shape parameters under a swap move.
2. Find a Kauffman-state (Thistlethwaite spanning-tree) proof of the Jones dominance. It should be the band-graph matching injection read on the Tait graph.
3. Alternating braids on 4 or more strands: is there a q-Christoffel analogue? Jones' formula no longer reduces to a single trace there.

Scripts: `poc/ordering/knots/jones_3braids.py` (Claims 1–3; runs in a few minutes) and `poc/ordering/knots/volume_3braids.py` (needs SnapPy).
