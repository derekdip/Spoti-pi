# Applications Stage 0 #6: alternating two drugs — does the commutator sign pick the schedule? (pre-registration)

Written before any drug-model computation.

## The rule being transferred
- Each dosing period of drug X (length τ) acts on a two-population state by P_X = exp(τ M_X).
  - M_X is a 2×2 Metzler matrix: growth and kill on the diagonal, phenotype switching off the diagonal.
- A periodic schedule uses a periods of A and b of B per cycle. Long-run growth per cycle is ρ(product),
  i.e. the spectral radius of the product matrix.
- The determinant is fixed by the composition. So, after normalizing to SL₂, ρ is monotone in the trace,
  and the theorem from Stage 0 #5 applies:
  - if det(P_A P_B − P_B P_A) > 0 (i.e. μ < 4), the evenly spread (Christoffel) schedule gives the
    **least** growth;
  - if det(P_A P_B − P_B P_A) < 0, it gives the **most**.

## Models
These are stylised two-population linear models in the standard form. Parameters are drawn from broad,
literature-typical ranges; nothing is fitted to patient data. Rates are per day, τ ∈ [3, 14] days.

**M1. Collateral sensitivity.**
- Phenotype X is killed by A and tolerant of B. Phenotype Y is the reverse.
- Net growth r ∈ [0.01, 0.1]. Kill k ∈ [0.05, 0.5] on the sensitive type, ε·k on the tolerant type,
  with ε ∈ [0, 0.2].
- Switching X→Y and Y→X:
  - **M1a:** symmetric, m ∈ [10⁻³, 10⁻¹];
  - **M1b:** asymmetric, ratio ∈ [1, 100].

**M2. Drug versus drug holiday (adaptive-therapy style).**
- Sensitive S and resistant R. Drug A kills S at rate k and R at ε·k.
- B is a holiday: both populations grow, and R pays a fitness cost c ∈ [0, 0.05].
- Switching S→R at m₁ ∈ [10⁻⁴, 10⁻²] and R→S at m₂ ∈ [10⁻⁴, 10⁻¹].

**M3. Sanity case.** One-way switching only (m₂ = 0 in M2). The matrices are triangular, so
det(commutator) = 0 and all orders must tie.

Sampling: 300 parameter draws per model. Compositions (a, b) with 2 ≤ a+b ≤ 12.

## Checks
**D1 (rule correct).** By brute force over all arrangements, the Christoffel schedule is:
- the minimum-ρ schedule whenever det > 0;
- the maximum-ρ schedule whenever det < 0;
- in ≥ 99% of (draw, composition) cases with |μ − 4| > 10⁻⁹ in relative terms.

M3 must tie to 10⁻⁹.

**Prediction P1.** For M1a (symmetric switching) det ≥ 0 always, so even alternation is always best.
Reason: P_A and P_B are then symmetric, so their commutator is antisymmetric with det = (entry)² ≥ 0.
- For M1b and M2, report the share of draws with each sign.

**D2 (effect size).**
- For each draw: best composition-matched schedule versus worst, and Christoffel versus block (AᵃBᵇ), using
  long-run growth per day = log ρ/((a+b)τ).
- Also tumour burden after a 20-cycle course from (1, 10⁻³). For M1 the start is (1, 1); see the report.
- **D2 passes iff**, in at least one model, the median burden ratio between the block and Christoffel
  schedules is ≥ 1.10, in either direction, over draws.

**D3 (literature).** Search antibiotic cycling vs mixing, collateral-sensitivity cycling, sequential versus
alternating chemotherapy, adaptive therapy and switched-system scheduling, for a commutator, det(AB − BA)
or "crossing" criterion.

## Decision
**GO iff D1 ≥ 99%, D2 passes, and D3 finds no prior statement of a commutator/determinant scheduling
criterion in that literature.**

Prior: D1 ~ certain (it is a theorem), D2 50%, D3 40%.
