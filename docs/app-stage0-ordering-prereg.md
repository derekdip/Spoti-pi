# Applications Stage 0 #5: the ordering principle for two-section ladders (pre-registration)

Written after one exploratory look and before the confirmatory runs. The exploratory look (not committed)
used 3 settings with μ < 0, where 0 of 4500 shuffles beat the Christoffel order, and 2 settings with μ > 4,
where most shuffles had *lower* attenuation than Christoffel.

## Setting
- A, B ∈ SL₂(R) are section transfer matrices, with the signs fixed so that tr A, tr B > 0.
- μ = tr²A + tr²B + tr²AB − trA·trB·trAB = 2 + tr[A, B].
- For a cyclic word w with a A's and b B's, the attenuation per section is
  γ(w) = arccosh(|tr w|/2)/(a+b), or 0 if |tr w| ≤ 2.
- C(a,b) is the lower Christoffel word, the most even interleaving. When gcd(a,b) > 1 it is a power of the
  primitive Christoffel word.

## Claims and checks
**T1 (theorem candidate, μ < 0).** If μ < 0 and tr A, tr B > 2, then γ(w) ≥ γ(C(a,b)) for every word w with
that composition.

Proof sketch, to be written in the report:
- tr[A,B] < −2 with hyperbolic generators gives a Fuchsian one-holed torus (Fricke/Goldman).
- Positive words are closed curves in homology class (a,b).
- Any closed curve is at least as long as the stable norm of its class.
- On the one-holed torus the stable norm of a class is realized by the simple geodesic, i.e. by powers of the
  Christoffel word (McShane–Rivin).

Check, required for the claim:
- Exhaustive over all words with a+b ≤ 16, for 8 random μ < 0 settings.
- Plus 10⁴ random shuffles with a+b = 60.
- **Zero violations**, beyond 10⁻¹⁰ relative.

**T2 (μ > 4, exploratory, with predictions).** Restrict to settings and words where every word's |tr| > 2
(the all-stopband case).
- Prediction P2a: C(a,b) is the **maximum** over all words in ≥ 95% of (setting, composition) cases,
  checked exhaustively for a+b ≤ 14 on 8 settings.
- Prior 50%. Literature context: Sturmian maximizing measures in ergodic optimization.

**T3 (where the switch is).** Scan μ through (0, 4), where the commutator is elliptic and the surface is a
cone torus, with tr A, tr B > 2.
- Prediction: Christoffel stays the minimum for all μ < 4. Prior 50%.
- The report states the observed switch point, whatever it is.

**T4 (which physical systems reach μ < 0).** Closed-form μ − 4 for:
- (a) lumped L–C ladders (done in Stage 0 #4: can be < 0);
- (b) mass–spring chains;
- (c) optical/acoustic uniform layers, [[cos δ, −sin δ/n], [n sin δ, cos δ]];
- (d) evanescent (barrier) layers, cosh/sinh.

Prediction: uniform layers (c, d) always give μ ≥ 4. Asymmetric lumped cells (a, b) can give μ < 0.

**T5 (effect size).** In the T1 settings, the median relative excess attenuation of random shuffles
(a+b = 60) over C(a,b) must be **≥ 5%** in at least one physically sensible setting. Below that, the
ordering effect is too small to matter for design.

**Literature check.** Search ergodic optimization / Sturmian minimizers of Lyapunov exponents, and "simple
geodesic shortest in homology class".

## Decision
**GO** (worth writing up as a design principle) iff:
- T1 shows zero violations;
- T4 finds μ < 0 in at least one engineering domain besides lumped LC;
- T5 ≥ 5%;
- the literature check does not show the sign-of-μ switch for transfer-matrix ladders.

Otherwise NO-GO, with the theorem kept as math.
