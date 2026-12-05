# HTH-1 results: no twisted rank-1 theta of Z[i] has the argument's local form; it fails at degree 4, for a structural reason

- **Predictions:** `docs/hth1-prereg.md`, committed at `34b3b41` before the code ran.
- **Code and output:** `poc/stepanov/hth1.py`, `hth1.log`, `hth1.json`.

## Verdict

| id | statement | prediction | result |
|---|---|---|---|
| H1 | with c = −i, some configuration is 3-integral to degree 20 | lean fail | **fail**: all six fail at total degree 4 |
| H2 | every c = 1 configuration fails | lean pass | pass, but trivially: all fail at the same place as c = −i |
| H3 | the configurations without β fail for both c | pass | pass |

**Every one of the 12 configurations fails first at the same coefficient:** the monomial z1^4, at total degree 4.

## Why

1. **The single-site slice is not integral.**
   - The coefficient of z1^4 lies on the slice in which only one site's variable is nonzero. There,
     G(0, v) = exp(2M(v)) = 1 + v^4/6 + …, where M = log(σ/sl) of the lemniscate.
   - The 1/6 has a 3 in its denominator. A unit twist changes it only by a unit of Z[i], and L+(X) = X + X^9/3 does
     not touch degree 4.
   - By (B3), β has no monomial at a single site, so exp(±β) cannot repair it.
2. **What the argument's form requires.** For Θ = U(g(Z))·exp(±β) with U integral, every single-site slice of Θ must
   itself be integral in the formal-group coordinate. A function integral in that coordinate automatically has full
   inert-prime divisibility of its derivatives: that is the lemniscate mechanism of §I.3.
3. **The one-variable obstruction of SRCH-1 says this cannot hold at this size.** The Z[i] theta integers are 0.33n
   too small in log-size to carry full divisibility.
   - Rescaling the variable by an element of Z[i] does not escape it. A scale λ adds n log|λ|² to the size, but it
     multiplies the degree-4 coefficient by λ^4, which is not divisible by 3 unless 3 | λ. And 3 | λ only shifts both
     sides together.
   - The degree-4 failure and the size deficit are two views of the same fact.

**Conclusion.** A rank-1 theta of Z[i], twisted or not, with or without exp(±β), cannot be the argument's kernel. The
argument's kernels live elsewhere: Hom-lattices between Hermitian lattices of high rank (8, 24, 40 in the smallest
instance), over a CM field of degree 16 or more.
- **Bookkeeping.** In that setting the size bound carries level and root-discriminant terms (−a log T, −a log Ω_E),
  and the count of forms carries Siegel–Weil and dimension terms (Rubinstein §6.6-6.7).
- **What this run shows.** Those are what give the room that rank 1 over Q(i) lacks. The single-site integrality
  needed by (III.81) is a statement about that larger setting, with no rank-1 Q(i) shadow.

## Where the search ends at this scale

| ingredient | rank 1 over Q(i) |
|---|---|
| Gaussian size | yes |
| local (B) for a twisted β | yes (B4-1) |
| single-site integrality of the theta in formal coordinates | **no**: fails at degree 4; impossible by the size count |
| one global kernel with both | impossible in this setting |

So the smallest explicit model of the argument's kernel needs higher rank or a larger CM field. Building one is a
substantial project: Hermitian lattices of rank ≥ 2 over a CM field with several embeddings, and theta functions in
matrix variables. It goes beyond a quick computational check.
