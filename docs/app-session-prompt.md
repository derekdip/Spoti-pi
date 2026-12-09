# Opening prompt — applications session (problem-first)

Paste everything below the line into a new session.

---

## Goal
Find out whether a specific piece of mathematics gives a **measurable win on a real computational problem**
that people already solve with existing tools. This is problem-first: the problem and the baseline come
before the math. "Fail as written" is an acceptable and useful outcome. A clean negative result is better
than a vague positive one.

## The math we're bringing (from earlier work in this repo)
- **Integrable kernels have rank-2 structure.** The sine kernel and the Christoffel–Darboux kernels of
  orthogonal polynomials can be written K(x,y) = (f(x)g(y) − g(x)f(y))/(x − y). So the kernel matrix
  satisfies a displacement equation of rank 2, and every far-apart block is exactly rank 2 after a
  diagonal scaling. (Earlier analysis of a sine-kernel note: rank 2 follows from the IIKS structure; the
  far-field cluster function decays like R⁻².)
- **Anytime certificates.** Refinement schemes that carry an exact bound on the remainder at every step, so
  a computation can stop early with a guaranteed error. (Taken from a Farey/Markoff-tree note; the idea is
  generic.)

## Candidate problems (choose one in Stage 0)
- **A. Monte Carlo integration with determinantal point processes (DPPs)** (Bardenet–Hardy). Sample N
  nodes from a multivariate orthogonal-polynomial-ensemble DPP in d = 2–3 dimensions, with N = 10³–10⁵.
  The variance decays faster than i.i.d. sampling, but exact sampling costs about O(N³).
  - Baseline: DPPy's multivariate OPE sampler.
- **B. Log-determinants and likelihoods for DPPs with integrable kernels** on n = 10⁵–10⁶ points, used in
  DPP likelihood fitting and Fredholm determinants such as gap probabilities.
  - Baselines: dense Cholesky, HODLR/H-matrix log-det, Bornemann's quadrature.
- **C. Diverse subset selection for recommendation or coresets.** Production kernels are usually low-rank
  embedding kernels with no integrable structure, so our math probably doesn't apply.
  - Include only if Stage 0 finds a natural integrable or translation-invariant kernel in that setting.

## Stage 0 — prior art: a go/no-go gate, before writing any code
For the chosen candidate, find out what already exists and which costs are already achieved. Cite every
source as a markdown link. Check at least these:
- **Displacement structure / Cauchy-like matrices.** Gohberg–Kailath–Olshevsky; superfast Cauchy-like
  solvers.
  - **This is the largest risk**: "displacement rank 2 gives fast algorithms" may already be the whole
    story.
- **Fast DPP sampling.**
  - Exact sampling: Hough–Krishnapur–Peres–Virág, the chain-rule sampler, Poulson's factorization-based
    sampler (2019), Dereziński–Calandriello–Valko's DPP-VFX, the α-DPP.
  - MCMC: Anari et al.
  - Kronecker and low-rank DPPs: Gillenwater et al.
- **1-D orthogonal polynomial ensembles and β-ensembles.** The Dumitriu–Edelman tridiagonal models already
  give O(N) sampling in one dimension, so a 1-D win is impossible. Gautier–Bardenet–Valko.
- **Fast determinants.** HODLR/H-matrix log-det (Ambikasaran et al., 2016), Bornemann's Fredholm
  determinants, Bardenet–Hardy and follow-ups.
- **DPPy:** its samplers and their documented complexities.

**Gate:** continue only if there is a concrete regime (d, N, accuracy) in which the best known method costs
at least 10× more than what the rank-2 + certificate structure could plausibly achieve, by a
back-of-envelope count. Otherwise write a short no-go report, switch to another candidate, or stop.

## Stage 1 — reproduce the baseline
Install the baseline and measure its wall-clock time and error on the target regime, on this machine. Use
the numbers it actually achieves, not the paper's.

## Stage 2 — pre-register, then commit before building
Write `docs/app-<name>-prereg.md` and commit it:
- **Task:** the exact problem, the sizes N, the dimension d, the kernel, and the accuracy metric.
  - Examples of metrics: total-variation distance on low-dimensional marginals, error in a known
    integral's variance, log-det error, a goodness-of-fit test against exact samples at small N.
- **Baseline:** the configuration from Stage 1.
- **Win condition,** for example: "≥ 10× faster than the baseline at equal accuracy, for N ≥ 10⁴" or
  "certified error ≤ ε at cost O(N log² N), verified for N = 10³ … 10⁵".
- **Correctness checks:**
  - exact agreement with dense computation at small N;
  - a positive control with a known closed form (for example, sine-kernel gap probabilities against
    Bornemann).
- **Kill criteria:** what result ends the project.

## Stage 3 — build and evaluate
Implement the method, run the pre-registered evaluation, and report every prediction as PASS or
FAIL-as-written. Label anything not pre-registered as post hoc.

## Working rules
- Code goes in `poc/app/`, documents in `docs/app-*`. Commit the pre-registration before any results;
  never edit a pre-registration after running.
- Report negative results plainly. Don't rescue a failed prediction by changing the metric.
- Treat claims of novelty as hypotheses until Stage 0 rules out prior art.
- The deliverable at each gate is a short markdown report: what was found, the numbers, the decision.
