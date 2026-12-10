# Applications Stage 0 #5: ordering principle — report. Verdict: NO-GO on novelty; every technical check passed

- Pre-registration: `docs/app-stage0-ordering-prereg.md` (8466c69).
- Code and log: `poc/filters/stage0_ordering.py`, `stage0_ordering.log`.

## Results against the pre-registered checks
**T1: PASS (μ < 0, tr A, tr B > 2).** The Christoffel (most even) order has the minimum attenuation:
- 0 violations in 960 exhaustive (setting, composition) cases, all words with a+b ≤ 16 (4 LC and 4 generic
  settings);
- 0 of 10⁴ random shuffles with a+b = 60.

**T2: PASS, prediction P2a correct (μ > 4, all-stopband).** Christoffel has the maximum attenuation in
728/728 cases.

**T3: the switch is exactly at μ = 4.**
- For every μ < 4 tested, including the cone-torus range 0 < μ < 4, Christoffel is the minimum.
- For every μ > 4, it is the maximum.
- At μ = 4, all orders tie.
- The prediction ("minimum for all μ < 4") was correct.
- Note μ − 4 = tr[A,B] − 2 = −det(AB − BA). The switch is the sign of det(AB − BA), and since
  det(AB − BA) = −(μ − 4), μ < 4 means det(AB − BA) > 0.

**T4: prediction correct.**
- Mass–spring chains have the same structure as LC ladders, and μ < 0 is possible:
  μ − 4 = ω⁴[(m₁s₁ − m₂s₂)² + ω² m₁m₂(m₁ − m₂)(s₂ − s₁)]/(s₁²s₂²).
- Uniform propagating layers (optics, acoustics, uniform lines):
  μ − 4 = (n₁² − n₂²)² sin²δ₁ sin²δ₂ / (n₁² n₂²) ≥ 0.
- Uniform evanescent layers, and mixed propagating/evanescent layers, are likewise ≥ 0.
- So for layered optics and acoustics, even interleaving is always the *most* attenuating order.
- For lumped LC and mass–spring cells, it is the most or the least attenuating, depending on the sign of μ − 4.

**T5: PASS, but narrowly.** At one sensible LC setting (μ = −2.8), random shuffles attenuate a median 9.1%
more than Christoffel, and the clustered order 28.7% more. Elsewhere the excess is ≤ 1.8%, and deep in the
stopband ~0.1%. The effect matters only near the stopband edge.

## Literature: the decisive point
[Laskawiec, arXiv 2406.16680](https://arxiv.org/html/2406.16680) classifies spectrum-maximizing products for
pairs of 2×2 matrices.
- **Read verbatim (Sections 1–5):**
  - "Co-parallel" pairs include the condition det(AB − BA) < 0.
  - "Crossing" is equivalent to det(AB − BA) > 0.
  - det(AB − BA) is tied to 2 − tr[A,B], i.e. to 4 − μ.
- **From a summary of later sections only, to verify:**
  - Theorem 9.7 (citing Jørgensen–Smith) says that for co-parallel pairs, the Christoffel word maximizes the
    spectral radius within each fixed composition.
  - No minimization result was seen.

What this means:
- The **maximization half** of our switch (μ > 4) is known, under that paper's co-parallel conditions.
- The **dichotomy itself** (the sign of det(AB − BA)) is exactly the crossing/co-parallel split in that
  literature.
- The **minimization half** (μ < 4) is the stable-norm fact for Fuchsian one-holed tori when μ < 0, which is
  standard geometry. For cone tori (0 ≤ μ < 4) I found no statement, but it is unlikely to be unknown to
  specialists.
- The physical reading may be unwritten: "lumped cells can flip, layered media cannot". That is an
  application note, not a new theorem.

Other search results: [Fernández, Christoffel words as extremal structures](https://arxiv.org/pdf/2607.24844);
[arXiv 0704.1897](https://arxiv.org/pdf/0704.1897) (arrangement dependence in binary stacks);
[arXiv cond-mat/0106378](https://arxiv.org/pdf/cond-mat/0106378) (antitrace maps).

## Decision per pre-registration
- T1, T4 and T5 pass.
- The literature condition fails: the switch is the known crossing/co-parallel dichotomy.
- **NO-GO as a novel design principle.**

What remains true and usable:
- **Design rule.** With two section types, compute μ − 4 from the component values:
  - if μ < 4, interleave evenly to *maximize* transmission;
  - if μ > 4, interleave evenly to *maximize* blocking.
  - Layered optical and acoustic stacks are always in the second case.
- The rule is useful near band edges and negligible deep in the stopband.

## Update: literature verified from the paper's text (HTML rendering of arXiv 2406.16680v2)
**Confirmed.** Theorem 9.7 is attributed to Jørgensen–Smith, "On certain semigroups of hyperbolic isometries",
*Duke Math. J.* 61 (1990) 1–10:
- "If (A,B) is co-parallel, then for any pair of positive integers a and b, the products that maximize the
  spectral radius in W(a,b) are cyclic permutations of the prefix…", i.e. the Christoffel word.
- The original was for SL₂(R) with tr A, tr B > 2, maximizing the trace.

**Confirmed.** Theorem 4.1: crossing ⇔ det(AB − BA) > 0. Theorem 2.2: det(AB − BA) = 2 − tr[A,B] (for
SL₂), i.e. 4 − μ.

**Not stated in that paper: any fixed-composition result for crossing pairs.** For crossing pairs it only says
that spectrum-maximizing products are A or B alone (Theorem 1.10(a)).

**So the novelty assessment is refined.**
- Our maximization half (μ > 4) is Jørgensen–Smith 1990.
- Our **minimization half for all crossing pairs (μ < 4)** is not in this paper.
  - For μ < 0 it follows from known hyperbolic geometry (stable norm).
  - For 0 ≤ μ < 4 (cone tori) we have numerical evidence only. See `docs/ordering-crossing-notes.md`: 0
    exceptions, plus a "no spurious local minima under swaps" property.
- A proof of the crossing-case minimization would be a small but genuine theorem, and the natural companion to
  Jørgensen–Smith. I have not checked Jørgensen–Smith's own paper for it.
