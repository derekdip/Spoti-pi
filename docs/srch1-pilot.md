# SRCH-1 pilot: looking for an object with both full inert-prime divisibility and Gaussian size (declared pilot, not scored)

## Finding 1: in one variable, Chebyshev's inequality itself rules it out at the natural normalisation

Let N be a nonzero integer whose square has logarithm L(n), and which is divisible by p^{⌊np/(p²−1)⌋} at every inert
prime p ≤ n. Then L(n) ≥ D_req(n) = Σ 2⌊np/(p²−1)⌋ log p. For the normalised Z[i] theta derivatives 4^k r_k of LIN-1
(n = 4k):

| n | log N² | D_req(n) | (log N² − D_req)/n |
|---|---|---|---|
| 120 | 364.3 | 405.0 | −0.34 |
| 200 | 707.5 | 778.5 | −0.36 |
| 300 | 1180.1 | 1273.0 | −0.31 |
| 400 | 1688.5 | 1821.9 | −0.33 |

- **The theta integers are too small to carry full divisibility.** The leading terms agree. The deficit is a constant
  of about 0.33 per unit n: it sits entirely in the linear term.
- **The lemniscate numbers are on the other side.** They exceed D_req by 2.8n to 4.9n, growing like n log n.
- **This is a rigorous obstruction for these specific integers**, not only an observation.

It is also the reason the argument cannot work with one variable:
- An unweighted exponent a/p^h has the expectation a(log a − γ + L′/L − log 2). It lacks the "−1" that the ramp
  (x/n − 1)_+ supplies.
- In the argument the ramp comes from the weight w at a second place: each minor absorbs one derivative,
  (a/p^h − w)_+ = w(x/p^h − 1)_+.
- So an object with both properties has to live in at least two variables, linked by the Frobenius-conjugation
  orbit.

## Finding 2: the plain two-variable Gaussian theta does not have it either

- **The objects.** T_{a,b} = Σ_{λ∈Z[i]} λ^a λ̄^b e^{−π|λ|²}, with z at one place and w at the conjugate place.
- **Their structure.** Each T_{a,b}/T_0 is Σ_j q_j s^{a+b−2j} π^{−j} (s = ϖ/π), with rational q_j and j ≡ b mod 2.
  PSLQ at 900 digits identifies them, for example 4 T_{2,2}/T_0 = s^4 + 2/π².
- **Their valuations.** For b ≤ 3 and a ≤ 49 the valuations at 3 and 7 grow like about a/8 and a/40. That is far
  below both the full model a·p/(p²−1) and the ramp Σ_{h odd} (a/p^h − b)_+ (`poc/stepanov/srch_pilot2.log`).

## What this says about the search

- **Neither simple object works.** The argument's kernels have both properties only "in particular coordinates"
  (Rubinstein §I.4.1): written p-adically as U(g(Z))·exp(±β), with g the inverse of the height-two logarithm and β
  satisfying hypothesis (B).
- **The explainer's one verified instance of (B), §III.12.9, is local.** It is a twisted series
  β̃(z, w) = m(z+w) − m(z) − m(w), with m = log(σ_c/t) on the curve Y² = X³ − cX and c^{(q−1)/4} ≡ −1 mod ℓ. It
  is not a global Gaussian object.
- **So no small explicit object with both properties is written down** in the sources read here: one global theta
  function whose local expansion satisfies (B).
- **Next step for a real search:**
  1. Reproduce the §III.12.9 example and check (B4) for ℓ = 3 and 7 to moderate degree.
  2. Ask whether the two-variable theta of a twisted Hermitian lattice over Z[i] (scaled by c) has that local
     expansion.
