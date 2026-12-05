# N3 in depth: how the higher-rank theta kernels get both size and divisibility

A reading of Rubinstein §III.5 (Theorem J and Lemmas 1-6), §III.4 (hook product, (III.66)-(III.70)) and Part II
§6.3-6.4. It is tied to our runs (SRCH-1, HTH-1, B4-1, MIN-1, RB-1). Worked numbers come from
`poc/stepanov/n3_budget.py` (log: `n3_budget.log`). They are an illustration evaluated from the theorem's own
formulas, not an experiment.

## The problem N3 solves

For a derivative of order A at an inert prime ℓ (q = ℓ²), two numbers must be compared:

- **Size:** log of the squared derivative ≈ A log A − A. This is one factorial: Gaussian size.
- **Divisibility:** v_ℓ ≈ γA, with γ = ℓ/(ℓ² − 1) = Σ_{h odd} ℓ^{−h}. This is full height-two divisibility.

In rank one no object has both (SRCH-1, LIN-1). Two runs showed why:

- **HTH-1.** The Gaussian theta of Z[i] is not of the form U·exp(β) in height-two coordinates.
- **The explainer's one-variable model (III.92).** Even when that form holds in one variable, the "exceptional"
  terms of β cut the rate from γ to ρ = 1/(ℓ² − 1). For ℓ = 3 that is 1/8 instead of 3/8. The cost is real:
  240/(ℓ + 1) units at κ = 240 in exact tests.

## The construction, in five layers

### Layer 1. Variables live at *sites*, which are the places above ℓ in one Frobenius orbit

- **The setting.** In the CM field E the inert prime ℓ splits into orbits of places of even length d. Site s + 1
  is reached from site s by Frobenius followed by complex conjugation.
- **The variables.** The kernel has variables X_{s,i,c}:
  - site s;
  - row i < N0;
  - column c < N1.
  These are combined by a *frame* ξ into Z_{s,q,c} = Σ_i ξ(s, i, q)·X_{s,i,c}.
- **This is where higher rank enters.** There are many rows and columns at each site, not one variable.

### Layer 2. The kernel's local form: Θ = U(g(Z)) · exp(±Σ_{q,c} β(Z_{·,q,c})), from Hypothesis (B)

- **U(g(Z)) carries the full divisibility, with no cost.**
  - g is the inverse of the height-two logarithm L(X) = Σ ℓ^{−e} X^{q^e}, taken in several variables.
  - Lemma 1: g's coefficients have valuation ≥ −(|n| − 1)ρ. This is the several-variable version of the
    lemniscate bound (TRIG-1, LEG-2/3; Theorem Le18).
  - U is any integral series. So U∘g, after multiplication by κ!, has valuation ≥ κ(1/(ℓ − 1) − ρ) = κγ: the full
    rate, whatever U is.
- **exp(±β) is the correction that a theta function needs.**
  - A Gaussian theta in these coordinates is not integral by itself (HTH-1 for rank one). The non-integral part is
    collected into exp(β).
  - β must be small enough not to spoil the rate. It needs weight 1/(ℓ − 1) at radius ρ.
- **Why β is that small.**
  - (B4) says exp(Δβ) becomes integral in height-two coordinates. That gives only weight ρ.
  - (B2), torus invariance under X_s ↦ ζ^{(−ℓ)^s} X_s, forces every degree to be divisible by ℓ + 1.
  - Lemma 2 (quantisation): an integer valuation bounded below by ρ − Nρ, with (ℓ + 1) | N, is automatically
    bounded below by 1/(ℓ − 1) − Nρ. The divisibility of degrees promotes the weight from ρ to 1/(ℓ − 1)
    (Lemma 3). This is a small, clean arithmetic trick.
- **The one exception (Lemma 4).**
  - The exceptional monomials X_s^{ℓ^α}·X_{s′}^{ℓ^{α′}}, with s + α = s′ + α′ and α + α′ odd, miss exactly one
    unit.
  - They couple two sites at odd distance h = α − α′. For the explicit β, equality holds at every exceptional
    monomial up to degree 800, so the loss is real.

### Layer 3. Radii: each variable pays for the exceptional links it touches

- **Proposition 5.** v(κ!·Θ_κ) ≥ Σ_i κ_i(γ − r_i) − (digit losses). The radii r_i ≥ 0 are free, subject to one
  condition (III.90): ℓ^α r_i + ℓ^{α′} r_j ≥ 1 whenever an exceptional monomial links variables i and j. Each
  link must be paid for by one of its two ends.
- **This is where one variable fails.** With one variable, it must pay for all its own links. The smallest link
  has α = α′ + 1, so r = 1/(ℓ + 1), and the rate becomes γ − 1/(ℓ + 1) = ρ.
- **What higher rank buys.** The top row (the one carrying the big derivative order A) takes a tiny radius ω.
  The variables at the linked sites s0 + h pay instead, with radius (1 − ℓ^h ω)_+.
- **Lemma 6** chooses ω optimally (ω = ℓ^{−j0}, with j0 the first odd scale at which the linked site's capacity
  exceeds A/ℓ^j0). The top row's net gain becomes
  top(s0) = Σ_{h odd} (A/ℓ^h − cap(s0 + h))_+.
  This is the ramp of (I.19), (II.46)-(II.47), and the source of the "−1" in M (MIN-1).

### Layer 4. Minors: why the linked site's cost is its *number of minors*, not its degree

- **The derivative.** It is P(∂)Θ(0), with P a product of minors (determinants) of the X variables, one minor per
  column group at each site.
- **A determinant is linear in each row.** So in every monomial of P the degree in one row's variables is at most
  the number of minors having that row (cap(s) = ν2(s) for ordinary rows). This is the "product-vanishing lemma"
  that MIN-1 checked symbolically: C minors absorb at most C hits in a linked direction.
- **What the cap does.** Each linked site pays (1 − ℓ^h ω)_+ per unit of degree, and its degree in the relevant
  row is at most cap. Without minors the linked degree would be as large as the derivative order itself, and the
  gain would vanish.
- **Worked numbers** (ℓ = 3, top row A = 3^8 = 6561, full gain γA = 2460.4):

  | linked-site cap w | top(s) = Σ_{h odd} (A/3^h − w)_+ | fraction of full |
  |---|---|---|
  | 0 | 2460 | 1.000 |
  | 1 | 2456 | 0.998 |
  | 10 | 2427 | 0.986 |
  | 100 | 2230 | 0.906 |
  | 1000 | 1187 | 0.482 |
  | 2187 = A/3 (no minors: degree comparable to A) | 0 | 0 |

  Minors keep w small (the cell weights; in the construction a/w ≥ exp(x^{ε/3})/3 for thin cells), so the loss
  is a ramp, not a collapse.

### Layer 5. The frame condition: Hermitian orthogonality mod ℓ, which is why the groups are unitary

- **The condition.** At each odd distance h, only one row at site s0 + h may be linked to the top row (it gets
  the label). Every other row must make the coupling vanish mod ℓ. This is the frame condition (III.99):
  v(Σ_q ξ(s0, 0, q)^{ℓ^h} · ξ(s, i, q)) ≥ 1.
- **Our observation.** For h = 1 and ℓ inert, x ↦ x^ℓ is the conjugation of F_{ℓ²}. So the condition says:
  the unlabelled rows are orthogonal to the top row for the Hermitian form Σ x̄_q y_q over F_{ℓ²}. The frame
  must be a Hermitian-orthogonal configuration mod ℓ. That is the natural home of the unitary groups and
  Hermitian lattices of the construction: the inert prime's Frobenius is conjugation.
- **Where it sits in the argument.** It is the "minor congruence" of Part II §6.3. The explainer takes the frames
  and labels from the source (§III.5 §6 (ii)) and does not use the congruence by name at this point.

## Why it works on the size side too: only the top row survives

- **The other rows earn little divisibility.** They are not top rows, so they receive only the linear-programming
  rate F(D) (the flow/dual LP of §5, solved in closed form for d = 2, (III.98)). For balanced sites that is
  ρ = 1/8 per box at ℓ = 3, not γ = 3/8. Worked: D = (1000, 1000) gives F = 250 = 0.125 per box.
- **But they also cost nothing in size.** The size bound for the lift (§III.4) contains the hook product H(A⁺) of
  the minors' diagram. By (III.69)-(III.70) every kernel row except the first is covered by a hook row at least
  as long, so its factorial cancels. RB-1 checked this in 2000 random interlacing cases, and the hook formula
  ‖p_λ‖² = H(λ) exactly.
- **So both sides reduce to the top row.**
  - Size: h(A) = A log A − A, one factorial: Gaussian.
  - Divisibility: Σ_{h odd} (A/ℓ^h − w_h)_+, nearly the full γA.
  This is exactly the one-dimensional comparison that rank one could not realise. The other rows are the
  machinery that absorbs the exceptional links (Layer 3) and makes the size come out Gaussian (hooks). They pay
  for themselves.

## Summary: what each ingredient does

| Ingredient | Job | Fails without it |
|---|---|---|
| height-two coordinates g = L^{−1} (Lemma 1) | full rate γ for the integral part U | trig / height one: no gain (TRIG-1) |
| exp(±β) with (B) | lets a *Gaussian* theta be written in those coordinates | the rank-1 theta is not of this form (HTH-1) |
| torus invariance + quantisation (Lemmas 2-3) | promotes β's weight from ρ to 1/(ℓ − 1) | the rate would be ρ |
| exceptional monomials (Lemma 4) | the one unavoidable loss, coupling sites at odd distance | — (they are forced: equality is attained) |
| several sites + radii (Prop. 5, Lemma 6) | moves that loss off the top row to linked sites | one variable: rate ρ instead of γ, (III.92) |
| minors (determinant linearity) | caps each linked site's cost at its number of minors w | linked degree ~ A: gain → 0 (table above) |
| Hermitian-orthogonal frames mod ℓ (III.99) | only one row per odd distance is linked | every row would pay |
| hook product (III.69)-(III.70) | non-top rows cost nothing in size | size would exceed one factorial |

## What is proved, and what is assumed

- **Proved in the explainer:** Lemmas 1-4, Proposition 5, Lemma 6, Theorem J for d = 2, and the hook formula and
  row comparison. Theorem J for d ≥ 4 is conditional on LP strong duality (cited; elementary, and checked for
  d ≤ 10).
- **Assumed from the source, and the actual new content:**
  - that the theta kernels of the construction *have* the form U(g(Z))·exp(±β) with (B1)-(B4) at every inert
    prime and every orbit (Loc.AdmB);
  - the frames and labels satisfying (III.99);
  - the passage from Taylor coefficients to lattices.
- **Evidence that (B) is possible at all:** one explicit β (d = 2, from the twisted curve Y² = X³ − cX), proved in
  all degrees (§III.12, Proposition Le22) and reproduced by B4-1. There is no example for d ≥ 4, and no example
  of a full kernel U with a Gaussian theta (HTH-1 rules out rank one).

## The remaining question

- Theorem J shows that *if* a Gaussian theta kernel of higher rank can be written as U(g(Z))·exp(±β) with (B),
  then minors and Hermitian frames deliver nearly full divisibility at Gaussian size.
- Whether the unitary theta kernels of the construction have that form is the content of Loc.AdmB. It is the
  single local statement with no classical model.
- A test within reach is the smallest case beyond rank one: a rank-2 Hermitian theta over Z[i] at ℓ = 3 (d = 2),
  checking whether its kernel factors as U·exp(β) with U integral. That is HTH-1 one rank up.
