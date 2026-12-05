# What new mathematics the Alpöge-Claude RH argument introduces: where, why, and what exactly

A synthesis note. The sources are Rubinstein's explainer (`scratchpad/rh/rub2.txt`; section numbers below are its
own) and our runs STEP-1, LIN-1, SRCH-1, B4-1, HTH-1, MIN-1, RB-1, TRIG-1 and LEG-2/3. Claims of novelty are the
explainer's, which marks them provisional ("a judgment made without a search of the literature", §III.9). Our runs
test mechanisms, never the hypotheses themselves.

## 0. What is *not* new (so it is not mistaken for the contribution)

The argument rests on many classical pieces; the explainer claims no novelty for them (§I.11 (a)-(b), §III.12).

| Classical piece | Role in the argument | Our check |
|---|---|---|
| Landau's one-sided criterion for RH | the target: G(x) ≤ x^{1/2+ε} on windows | — |
| Chebyshev's principle Σ e_p log p ≤ log\|N\|, in Bost's slope form | the frame: divisibility against size | — |
| Height-two formal groups at inert primes (Lubin-Tate, Honda, Deuring, Hurwitz, Katz) | the gain a·p/(p² − 1) | TRIG-1, LEG-2/3. LEG reproduced §III.12 in a weaker form, see its correction |
| Fock/Bargmann space, ‖z^a‖² = a! | the size of a derivative | SRCH-1 |
| Kronecker's limit formula / Chowla-Selberg | the period in the linear term | LIN-1 |
| Siegel/Shimura mass formula, Weyl dimension, the hook product | the count of forms | RB-1 |
| Rallis inner product, Weil/Howe/Kudla theta correspondence, Jacquet's relative trace formula, Stuhler-Grayson slopes | standard machinery | — |
| Stepanov's method | the model for counting with multiplicity | STEP-1 |

## 1. The new ideas, one by one

### N1. Multiplicity from a chain of theta lifts (the √x mechanism)

- **What.** The argument composes m theta lifts between unitary groups of growing rank (§I.7, Part II §6.2). The
  inert-prime divisibility is collected once per lift, so the divisibility gain is multiplied by m. This plays
  the role that vanishing to high order plays in Stepanov's method over finite fields: there an auxiliary
  polynomial vanishes to order m at every point; here a lattice map is divisible m times over.
- **Why it is needed.**
  - Costs paid once (sizes at the two ends of the chain) become x/m after normalisation. Costs paid per step
    become m.
  - Without a chain (m = 1) the error is of order x: no information beyond the prime number theorem.
  - With per-step cost m the balance x/m = m gives m ≈ √x and exponent 1/2, exactly RH's exponent. A per-step
    cost of m² would give only 2/3 (§I.8).
- **Where the novelty is.** Stepanov's method lives over function fields, where the Frobenius supplies the
  multiplicity for free. Over Q there is no Frobenius. The argument manufactures multiplicity from automorphic
  lifts and carries it in lattices rather than polynomials.
- **Our evidence.** STEP-1 reproduced the √p balance of Stepanov exactly, and the 2/3 counterfactual. RB-1
  showed that the exponent 1/2 comes only from the balance of x/m against m. Rank and table size cost nothing in
  the exponent; they are paid for in sizes (b = exp(x^ε)).

### N2. Divisibility against size, carried to the term linear in the order

- **What.** For a derivative of order a, both sides of Chebyshev's inequality grow like a log a. The argument
  makes the two sides agree in the coefficient of a as well (Part II §6.6-6.7, (II.58)-(II.59)). The surviving
  term is exactly M = a(log a − 1 − γ + L′/L(1, χ_D) − log w), and the prime sum P has the same main term
  (II.14).
- **Why it is needed.**
  - a ≈ bx, so any constant left over per derivative becomes an error of order x after normalisation: no
    better than Chebyshev.
  - Classical Chebyshev-type arguments control ψ(x) only up to constant factors (0.92…1.1). They can never
    reach the linear term, let alone √x.
- **What exactly makes the linear terms agree** (each piece checked by us):
  - log a − 1 is Stirling, from the Gaussian norm a!;
  - −γ + L′/L is the period. Size side: log Ω_E. Prime side: Mertens in progressions. The two agree by Kronecker's
    limit formula (LIN-1: agreement to 40 digits);
  - −1, a second time, and −log w come from the weights: the ramp (a/p^h − w)_+ of the minor mechanism (MIN-1),
    and the mass/dimension count (RB-1).
- **Where the novelty is.** Bost's slope method and the Arakelov form of Chebyshev's inequality are classical.
  Using them at the precision of the linear term is new: it makes every constant of the construction (period,
  mass, Stirling, ramp) cancel exactly against analytic number theory.

### N3. Theta kernels with both Gaussian size and full height-two divisibility (Hypothesis (B), Theorem J)

- **What.** The local theorem (§III.5): the theta kernel has the form Θ = U(g(Z))·exp(±β) with U integral in the
  coordinates of the height-two logarithm. Theorem J then gives the full inert-prime divisibility of its
  derivatives, with the ramp loss at linked sites, while Θ keeps Gaussian size.
- **Why it is needed.** N2 needs one object with *both* properties.
  - SRCH-1 and LIN-1: every classical object has one property, not both. The lemniscate numbers have full
    divisibility (TRIG-1: within 2%) but twice the Gaussian size. Theta derivatives of Z[i] have Gaussian size but
    a divisibility deficit of about 0.33·n.
  - HTH-1: a rank-1 theta cannot have the form U·exp(β).
  - So the kernel must have higher rank. This is the one ingredient with no classical model.
- **Status.**
  - (B) is proved only for the one explicit series β of §III.12 (B4-1 reproduced it).
  - Theorem J is proved for d = 2 and conditional for d ≥ 4.
  - (B) for the actual kernels is taken from the Lean development.
  - MIN-1: its linked-site mechanism holds, with slack, in the one example.

### N4. Uniform bounds for twisted Galois cohomology (Theorem G and list (C))

- **What.** Theorem G (§III.9) bounds, uniformly, the plus parts of twisted Galois cohomology groups Sha_ℓ(E, e):
  - over the CM fields E = Q(ζ_{4n} + ζ_{4n}^{−1}, √−q, √−d), of degree 4n ≈ x^{2+8ε};
  - for all primes ℓ, including the small ones;
  - for all twists e up to x^{401};
  - by congruence numbers of automorphic forms.
- **Why it is needed.** The theta lifts need not map integral lattices to integral lattices. The denominators
  are assembled prime by prime by twisting with characters, and comparing the choices costs an error bounded by
  the lengths of these groups (Proposition G2). If the lengths were not bounded, the per-step cost would not be
  O(m).
- **Where the novelty is.** By the explainer's provisional list (C), these have no identified counterpart in the
  literature:
  - Theorem G itself;
  - its count lemmas (CountI-V, SumIn, SumOut, PropGK, OneCharU_s);
  - a density statement for GSp₄ images;
  - LemmaK in the small-prime range (Soulé covers p ≥ 4n′ − 1 only).
- **What it uses.** Ferrero-Washington (vanishing of μ), Kato's Euler systems, modularity lifting.
  "An upper bound for the plus part … by a congruence number … uniform in the field and the twist, is not a
  published theorem as far as we know."
- **Our evidence.** RB-1: the twist index needed is x^{398.5+58ε}, just under the x^400 that Theorem G is quoted
  for. The m^5 in the word count sets that index.

### N5. Limit multiplicity with a rate, and the even-spread rank bound

- **What.**
  - (R3) of §III.8: the multiplicity D of a discrete-series representation of a unitary group in r variables
    equals its trace-formula prediction D*, up to a factor exp(−c r f log r), once the weight gaps are at least
    C r^19 f^5 log(b rd_E).
  - With moment estimates (S) from a relative trace formula, this shows that the images of the many lifts are
    spread evenly: Σ T*T is close to a multiple of the identity.
  - So the mean slope, not just the maximal slope, is controlled (H8).
- **Why it is needed.** One map of small rank controls only the maximal slope of its target, which can be far
  from the average and would lose the main term (§I.7, "Rank").
- **Where the novelty is.** Limit multiplicity is classical (de George-Wallach, Clozel). The explicit rate in
  this range, and its use to fill a target lattice evenly, are part of the new combination.
- **Our evidence.** None of our runs tests this (RB-1 only checked its bookkeeping).

### N6. The construction at every scale (Hypothesis (H12))

- **What.** Data satisfying (H0)-(H11) exist at every x in windows [Z, Z^{3/2}] with Z arbitrarily large, with
  constants independent of x and auxiliary primes q, d for which Estimates B and C hold.
- **Why it is needed.** The Landau criterion needs the bound on whole intervals, not at isolated scales.
- **Status.** Assumed. The source's O23 gives only an unbounded set of admissible scales, and §III.10 gives no
  classical description of the forms on the non-compact groups.

## 2. Where the new mathematics enters the chain

```
Landau criterion (classical)
  └─ need: G(x) ≤ x^{1/2+ε} on [Z, Z^{3/2}]             ← N6 supplies data at every such x
       └─ (M): Σ (P − M) ≤ B·x^{Cε}(x/m + xm/k + m + k/n²)
            ├─ the main term M matches exactly           ← N2 (with Kronecker, Stirling, mass formula)
            ├─ x/m, m: gain collected m times            ← N1 (chain of lifts)
            ├─ divisibility of each lift                 ← N3 (kernels with (B))
            ├─ denominators per lift O(1) in log         ← N4 (Theorem G)
            └─ mean slope, not max slope                 ← N5 (limit multiplicity, relative trace formula)
```

Each arrow is a place where a classical argument stops:

- Chebyshev stops at constants (needs N2).
- One auxiliary object gives exponent 1 (needs N1).
- Classical theta or elliptic objects lack size or divisibility (needs N3).
- Lifts are not integral (needs N4).
- One map loses the average (needs N5).
- Isolated scales do not give RH (needs N6).

## 3. Why this is the right place for something new: the obstruction we found

Our runs located one concrete obstruction, which N3 is designed to pass. In the classical world (rank 1, Q(i)):

| Object | Gaussian size | Full height-two divisibility |
|---|---|---|
| Lemniscate numbers A_n | no (twice the size; SRCH-1) | yes: ⌊np/(p² − 1)⌋, Theorem Le18; within 2% in TRIG-1 |
| Theta derivatives of Z[i] | yes | no (deficit ≈ 0.33n, SRCH-1) |
| Trig analogues (circle, height one) | — | no gain at all (TRIG-1) |
| Rank-1 twisted theta in U·exp(β) form | — | impossible (HTH-1) |

The Chebyshev deficit of the theta objects is a rigorous obstruction (SRCH-1). Size and divisibility cannot both
hold for a rank-1 classical object. The argument's answer is higher-rank kernels whose minors absorb the linked
derivatives (MIN-1: the cost is real, and the ramp bounds it from below). The single genuinely new local
statement, (B), is the assertion that this works.

## 4. If one wanted to check the new mathematics, in order

1. **N3**, (B) for the actual kernels at all inert primes and d ≥ 4. This is the one ingredient with no
   classical model, and it is upstream of (H6), (H7) and (H8).
2. **N4**, Theorem G and list (C). These are new arithmetic theorems, uniform in the field and the twist, which
   rest on Iwasawa theory and Euler systems.
3. **N6**, the uniform supply of data on whole windows.
4. **N5**, the rate in limit multiplicity, and the moment bounds.

N1 and N2 are the architecture. They are new as a combination, and their bookkeeping checks exactly (LIN-1,
MIN-1, RB-1, and the explainer's random tests of Theorem M). They are not where a gap would hide.


## Update (5 Dec 2026)

See `docs/rh-lean-audit.md`. In the shortened Lean proof (Sernau et al.), N3 is replaced by an explicit normal form θ(ϖz) = W·exp(c_ϖ Ξ) with partner couplings. N4 is replaced by Euler-system Selmer bounds, and N6 by a second-moment spanning theorem. The pdv/zero-chain concern raised in the N3 note is not a soundness issue for a hypothesis-free, axiom-clean theorem.
