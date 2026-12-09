# Applications Stage 0 — lattice rules from recursion (continued fractions, Zaremba, d ≥ 3): **NO-GO**

**Gate:** is there a regime where a recursion- or continued-fraction-based construction of rank-1 lattice
generating vectors could plausibly beat the practical baselines by at least 10×, in construction cost or in
integration error?

## Prior art
- **Construction cost is not a bottleneck.**
  - Fast component-by-component (CBC) construction costs O(s·n log n) with O(n) memory and computes the same
    vector as plain CBC ([Nuyens–Cools 2006](https://www.ams.org/journals/mcom/2006-75-254/S0025-5718-06-01785-6),
    [thesis](https://nines.cs.kuleuven.be/research/phdtheses/2007/dirkn)).
  - Successive-coordinate-search variants are also fast ([Ebert–Leövey–Nuyens](https://arxiv.org/abs/1703.06334)).
  - Tools: Lattice Builder / LatNet Builder.
  - Searches over Korobov vectors run in O(dN log N) via the FFT
    ([Dick–Pillichshammer lecture notes](https://www.math.unipd.it/~alvise/PHD_2024/LEZIONI/MONTECARLO/PDF_MONTECARLO/DICK_Lattice%20Rules.pdf)).
  - A closed-form, search-free rank-1 rule and subgroup lattices already exist
    ([Lyu, NeurIPS 2020](https://proceedings.neurips.cc/paper/2020/file/456048afb7253926e1fbb7486e699180-Paper.pdf),
    [arXiv 2609.35177](https://arxiv.org/abs/2609.35177)).
- **The algebraic (number-field) analogue of continued fractions for d ≥ 3 is Frolov cubature.** It has been
  optimized numerically up to d = 10 with N ≈ 10⁶ points
  ([Kacwin–Oettershagen–Ullrich–Ullrich](https://arxiv.org/abs/1802.08666),
  [Chebyshev–Frolov](https://arxiv.org/abs/1606.00492)).
- **Multidimensional continued fractions** (Jacobi–Perron, Brun, lattice-reduction variants) are well studied
  ([arXiv 2303.07777](https://arxiv.org/abs/2303.07777),
  [Berthé](https://www.irif.fr/~berthe/Articles/frac-arith-Leiden.pdf)). I found no lattice-rule construction
  built from them; the experiment below suggests why.
- **Zaremba's conjecture is deep and active.**
  - Density one with bound 50 ([Bourgain–Kontorovich](https://annals.math.princeton.edu/2014/180-1/p03)),
    improved to bound 5 by Huang.
  - Prime denominators with a bound O(√log q) is claimed in a 2026 preprint
    ([Shkredov, arXiv 2603.14116](https://arxiv.org/abs/2603.14116); unverified).
  - Bounds of the Korobov type ([arXiv 2212.14646](https://arxiv.org/abs/2212.14646)).
  - This is a pure-mathematics target, not an applications target.
- **Extensible lattice sequences** are the real open need, and they are being worked on
  ([arXiv 2610.10543](https://arxiv.org/abs/2610.10543)).

## Exploratory experiment
Code: `poc/app/stage0_lattice3d.py` and `stage0_lattice3d_rec.py`. The quality measure is the worst-case
error in the unweighted Korobov space with α = 2, in d = 3, relative to the best Korobov vector (exhaustive
search).
- **Sanity check, d = 2:** the Fibonacci lattice (n = F_m, z = (1, F_{m+1})) **equals the optimum**; the ratio
  is 1.000 at n = 89, …, 6765.
- **CBC ≈ best Korobov** (ratio 0.93–1.06). A random vector is about 2× worse.
- **Recurrence analogue in d = 3** (n = u_m, z = (1, u_{m+1}, u_{m+2})):

| Recurrence | Ratio for n from about 200 to 25 000 |
|---|---|
| totally real cubic x³+x²−2x−1 | 1.2 → 2.6, worsening with n |
| tribonacci | 1.2 → 4.0, worsening with n |
| plastic x³−x−1 | stable at 1.2–1.5 |

- **Root of a cubic mod a prime p:** typically 1.2–2×, and up to 8× worse.

The optimality of the Fibonacci lattice does not carry over to recurrences in d = 3. Even the best case,
the plastic recurrence, is about 30% worse than a search that costs O(n log n).

## Decision
**No-go.**
- There is nothing to gain in construction cost, because fast CBC is already near-linear.
- The recursion constructions lose on quality.
- The principled algebraic route (Frolov) is mature.
- What remains is a mathematics question: why does the plastic recurrence stay within a bounded factor of
  optimal while the others drift? A guess, not tested: the plastic number is the smallest Pisot number,
  with complex conjugates of small modulus. That is not an application.
