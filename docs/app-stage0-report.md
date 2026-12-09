# Applications Stage 0 — prior-art gate for DPP and integrable-kernel candidates: **NO-GO**

Gate (from `docs/app-session-prompt.md`): continue only if some concrete regime exists where the best known
method costs at least 10× more than what rank-2 plus certificate structure could plausibly achieve.

## A. Monte Carlo integration with multivariate orthogonal-polynomial-ensemble DPPs — no-go

**Current state of the art** is Gautier–Bardenet–Valko,
[arXiv 2604.19698](https://arxiv.org/abs/2604.19698) (v1 April 2026; arXiv comment "NeurIPS 2019"), with the
code in [DPPy](https://arxiv.org/abs/1809.07258):
- **Sampler:** exact chain-rule sampling, in Gram–Schmidt form, with rejection sampling.
- **Rejections:** the expected total is about **2^d·N·log N**, and the paper says rejections dominate as d
  grows.
- **Timing:** N = 1000 in d = 2 takes under a minute on a laptop; it used to take hours. N = 1000 is the
  largest sample reported.
- **d = 1 is solved:** the tridiagonal model is rejection-free and runs in O(N²)
  ([Bardenet–Hardy](https://arxiv.org/abs/1605.00361)).

**The structural premise fails in d ≥ 2.** This was checked with an exploratory computation,
`poc/app/stage0_blockrank.py`: the ε-rank (ε = 1e−10) of the kernel block between two well-separated
clusters, using orthonormal Legendre features.

| d | N | Block rank |
|---|---|---|
| 1 | 50 → 800 | **10, constant** |
| 2 | 55, 210, 465, 820 | **32, 57, 85, 115, growing like about 4√N** |

This is what the multivariate Christoffel–Darboux formula predicts: its displacement rank is set by the
number of top-degree polynomials, about N^{(d−1)/d}, not 2. So the "rank-2" structure exists only in d = 1,
which is already solved.
- In d = 2, hierarchical compression would at best remove a factor of about √N from the linear algebra. But
  the paper puts the dominant cost in rejections, together with the O(N) feature recurrences per proposal.
- No regime with a plausible 10× gain was found at N values anyone uses.
- **Demand is also low:** DPP Monte Carlo is mostly a research tool, and quasi-Monte Carlo is the practical
  competitor.

## B. Log-determinants and Fredholm determinants for integrable kernels — no-go (solved)
- **Integrable kernel matrices at scattered points are Cauchy-like with displacement rank 2.** Superfast
  solvers, with determinants as a by-product, exist for this class:
  - Pan's superfast Cauchy-like algorithms ([MaRDI Q1978119](https://portal.mardi4nfdi.de/wiki/Item:Q1978119));
  - HSS solvers at O(n log² n), using HSS rank O(log n), with software in
    [hm-toolbox](https://arxiv.org/abs/1909.07909);
  - the displacement-structure solvers of [arXiv 1004.1988](https://arxiv.org/abs/1004.1988);
  - an ε-rank bound O(ρ log n log 1/ε) for submatrices ([arXiv 2502.09823](https://arxiv.org/abs/2502.09823)).
- The constant block rank 10 in the table above is exactly this known structure.
- Fredholm determinants such as sine-kernel gap probabilities are handled by Bornemann's quadrature method,
  which converges exponentially with small matrices.

## C. Diverse subset selection — not applicable
- Production kernels are low-rank embedding kernels with no integrable structure.
- Sampling for them is mature: [DPP-VFX](https://arxiv.org/abs/1905.13476),
  [tree-based repeated sampling](https://proceedings.mlr.press/v97/gillenwater19a/gillenwater19a.pdf),
  [Barthelmé et al. 2023](https://proceedings.mlr.press/v206/barthelme23a/barthelme23a.pdf),
  [Poulson](https://arxiv.org/abs/1905.00165), and
  [sampling without eigendecomposition](https://arxiv.org/abs/1802.08429).
- I found no rank-structured (HODLR/HSS) DPP sampler. It would bring no gain for low-rank kernels, though,
  so this gap is not an opportunity.

## Correction to the opening prompt
"Far-apart blocks are exactly rank 2 after diagonal scaling" was wrong:
- Rank 2 is the **displacement** rank.
- Far-field blocks have **numerical** rank O(log 1/ε), about 10 at 1e−10 in d = 1.
- In d ≥ 2 the far-field rank grows like N^{(d−1)/d}.

## Decision
No-go on A, B and C as framed. The sine-kernel and integrable-kernel structure is already exploited by the
classical displacement-structure and HSS literature, and the only open problem (d ≥ 2) lacks that structure.
