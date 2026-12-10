# Applications Stage 0 #6: alternating two drugs — report. Verdict: GO as written, with a narrower meaning than expected

- Pre-registration: `docs/app-stage0-drugs-prereg.md` (d35e92e).
- Code and logs in `poc/drugs/`:
  - `stage0_drugs.py` / `.log` is the pre-registered run.
  - `posthoc_sign.py` and `posthoc_induced.py` / `.log` are **post-hoc**.

## Pre-registered checks
**D1: PASS.** The commutator sign picks the extremal schedule in 59 400/59 400 (draw, composition) cases
across M1a, M1b and M2. The M3 sanity case (triangular) ties in all 19 800 cases.

**Prediction P1: confirmed, and more than predicted.**
- det(commutator) > 0 in **every** draw of **every** model: 900/900, not just M1a.
- So in all pre-registered models the rule's answer is always the same: **spread the two treatments as evenly
  as possible.**

**D2: PASS.** Median burden ratio, block (AᵃBᵇ) over Christoffel, after 20 cycles:

| Model | (4,4) | (6,2) |
|---|---|---|
| M2 (drug/holiday) | 3.46 | 1.79 |
| M1 | 10⁶–10⁹ | — |

- The M1 figure reflects up to 56 days of unchecked growth of one type inside a block. It is real within the
  model but extreme.
- M3 has zero asymptotic difference, as required. Its finite-course ratios (≈ 3) are transients from the
  initial state.

**D3: no commutator or determinant criterion found.** The cycling-vs-mixing literature is contested:
- [Bergstrom et al. 2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC516530): mixing beats cycling over broad
  conditions;
- [Beardmore et al. 2017, MBE](https://academic.oup.com/mbe/article/34/4/1023/3056977): neither is a priori
  better, and policies of either kind can win.

Within-host scheduling papers set the switch timing by optimal control:
- [collateral-sensitivity scheduling](https://link.springer.com/article/10.1007/s11538-018-0434-2);
- [non-genetic resistance scheduling](https://www.biorxiv.org/content/10.1101/2021.05.11.443672v1), where
  continuous treatment is optimal for fitted parameters and alternation is optimal for others.

**Decision per pre-registration: GO.**

## Post-hoc analysis: why the sign was always positive, and when it flips
- **(a) The rule can be read directly from the rates.** sign det[e^{τM_A}, e^{τM_B}] = sign det[M_A, M_B] in
  5000/5000 random generator pairs.
- **(b) A closed form.** Write M_A = [[·, b], [c, ·]] and M_B = [[·, f], [g, ·]], with p and q the diagonal
  differences (the relative selection under A and B). Then

  det[M_A, M_B] = −(bg − cf)² + (pf − qb)(pg − qc).

  - **Same switching under both treatments** (all pre-registered models): det = (p − q)²·bc ≥ 0. Even
    alternation is *provably* optimal, for any doses and any composition.
  - **Opposite selection** (p < 0 < q, the usual rationale for alternating): the second term is ≥ 0. A flip
    needs the switching-asymmetry term (bg − cf)² to dominate.
  - Numerically, with drug-induced switching (drug pushes cells into the tolerant state, holiday pushes them
    back), the flip rate is:
    - 0/2000 under strong selection;
    - 2/2000 under moderate selection;
    - 46/2000 under weak selection.
  - In every flipped case the even schedule is no longer optimal, as the theorem says. But the effects there are
    small, around 1%.
- **(c) Reading.** For two-type linear within-host models with fixed dose counts:
  - Even interleaving is optimal **unless** selection is weak compared with how differently the two treatments
    change switching.
  - That gives a crisp, checkable version of "mixing beats cycling", together with its exception (drug-induced
    plasticity with weak kill).

## Caveats
- Linear two-type models only. No pharmacokinetics, no competition, no hospital-level transmission (where
  Beardmore's counterexamples live).
- Parameters are stylised ranges, not fitted.
- The dichotomy is classical matrix theory (Stage 0 #5). What is new is applying it to scheduling and the
  closed-form criterion in rates.

## Next step if continued
Take one published, fitted within-host model with drug-induced plasticity, e.g. the non-genetic-resistance
melanoma model above.
- Compute det[M_A, M_B] at its fitted parameters.
- Check whether the criterion explains its finding (continuous vs alternating) without optimal control.
- That would be the first real-data test.
