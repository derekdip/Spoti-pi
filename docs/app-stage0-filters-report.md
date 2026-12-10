# Applications Stage 0 #4: Sturmian LC-ladder filters — report. Verdict: NO-GO for design, with one wrong prediction worth keeping

- Pre-registration: `docs/app-stage0-filters-prereg.md` (fb6731e).
- Code and log: `poc/filters/stage0_filters.py`, `stage0_filters.log`.

## C0 structure

**C0a: PASS.** On 20 random filters, the Fricke sum is constant over the Christoffel-word tree to 10⁻⁵⁵.

**C0b: prediction FAILED.** I predicted μ ≥ 4, as for the Fibonacci Schrödinger operator. The closed form is

  μ − 4 = ω⁴·[(C_A L_B − C_B L_A)² + ω²·L_A L_B C_A C_B·(C_A − C_B)(L_A − L_B)].

- This is negative whenever (C_A − C_B)(L_A − L_B) < 0 and ω is large enough. μ reached −1987 in the random sample.
- In every all-escape case tested, μ < 0.
- **Consequence:** with μ = 2 − 2cosh(ℓ/2), these filters sit on the *Fuchsian* side.
  - Their attenuation-vs-composition function is exactly the length function (stable norm) of a hyperbolic
    one-holed torus.
  - That torus has boundary length ℓ, set by the component values.
  - So the torus identities from `docs/farey-markoff-checks.md` (gap law, cell certificate, Hines-type sums)
    apply to LC ladders verbatim. LC ladders differ from the Schrödinger case here, which is always μ ≥ 4.

## C1 the kink law in physical filters: PASS
**Implementation note.** The first draft omitted the −N(m) term in the kink bookkeeping, and gave large
mismatches. I fixed it before any evaluation was accepted. The script now carries a comment saying so.

**C1a: 12/12.** At each of α₀ = 1/2, 1/3, 2/5, the attenuation per section γ(α) has a kink:
- the kink equals g = log((c² − μ)/(c² − 4));
- the jump in γ′ equals (#A + #B)·g;
- both to ~10⁻⁵⁰ (2 parameter sets × 2 frequencies).
- Kink sizes fall fast with depth: about 0.08 at 1/2, 4·10⁻³ at 1/3, 10⁻⁵ at 2/5.

**C1b.** The direct 2·10⁶-section Fibonacci chain gives Lyapunov exponent 1.487849. The Fibonacci-word
convergents give 1.487849. Relative difference 1.6·10⁻⁷.

## C2 application value: FAIL as written, so NO-GO
**C2a: partial.** The mixed regime is the first ω below 2.6 where a depth-10 approximant enters a passband.
There μ ≈ 7.2 > 4.
- **Where c² > μ**, the law still holds exactly (10⁻⁵⁸), with g < 0: the kink is concave. This covers all 3
  points of parameter set 2, and α₀ = 2/5 of set 1.
  - (The γ′-jump "rel = 2.0" printed in the log comes from comparing |jump| with a signed g. The magnitudes
    agree.)
- **Where 4 < c² < μ**, the formula is undefined and the law fails: α₀ = 1/2 and 1/3 of set 1.
- So near passbands, where a designer works, the law covers only part of the parameter space.

**C2b.** Two searches found no statement of the composition-kink law. Adjacent results:
- trace maps and Fricke invariants for substitution chains;
- zero Lyapunov exponent on the spectrum for irrational Sturmian operators;
- trace-based band criteria for multilayers.

Sources: [arXiv math-ph/9904025](https://arxiv.org/pdf/math-ph/9904025),
[arXiv 1210.5753](https://arxiv.org/pdf/1210.5753), [arXiv cond-mat/0412720](https://arxiv.org/pdf/cond-mat/0412720),
[arXiv 2012.14744](https://arxiv.org/pdf/2012.14744). This is not proven absent.

## Reading
- **Math/physics, worth keeping.** In the deep stopband, a two-section Sturmian LC ladder *is* a hyperbolic
  one-holed torus.
  - Attenuation over all compositions is the torus's length function.
  - Its kinks at rational compositions are given exactly by the gap law.
  - The boundary length comes from the L's and C's.
  - This is a clean dictionary, and it is the opposite of my prediction.
- **Design leverage: little.**
  - The kinks are large only at the simplest ratios, and tiny beyond them.
  - Deep-stopband attenuation is already easy to compute by transfer matrices.
  - Near passbands the law is only partial.
- **Stop this line as an application.** A short note on the LC ↔ one-holed-torus dictionary is a possible
  side product.
