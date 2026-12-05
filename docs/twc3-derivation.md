# Why the sporadic primes are where they are: a derivation

TWC-1 and TWC-2 established *that* the jets behave as observed. This note derives *why*. Each step is either proved
here or reduced to a standard theorem, which is named. `docs/twc3-prereg.md` turns the derivation into exact,
falsifiable predictions, constants included.

## Setting and notation

- **The curve.** K = Q(i) and E : y² = x³ − x. Write x = ℘(z) and y = ℘′(z)/2 for the lattice ϖZ[i]. Then
  dx/(2y) = dz, so z is the formal logarithm of E in the standard parameter T = −x/y, with z = T + O(T⁵).
- **The jets.**
  - J_n = dⁿ/dzⁿ of ℘ (twisted: Σ_c χ_q(c) ℘⁽ⁿ⁾(w_c), with w_c = cϖ/q).
  - (℘ − z⁻²)⁽ⁿ⁾(0) (untwisted).
  - The useful index is k = n + 2.
- **The primes.** p = 𝔭𝔭̄ is a split prime, and q is an auxiliary prime with q ≠ p.

## Step 1. Periodicity mod p − 1 comes from the Hasse invariant

Let D be the invariant derivation, D = d/dz. On functions of (X, Y) = (℘, ℘′/2) it acts by
D X = 2Y and D Y = f′(X), where f = X³ − X. So D² X = 2f′(X), and in general D^{2r+1} X = Y·Q_r(X).

**Recursion.** D(Y·Q) = f′Q + 2fQ′, and D(Q(X)) = 2YQ′. Each pair of steps raises the degree in X by at most one,
so deg Q_r ≤ r.

**Mod p**, D^p is again a derivation: by Leibniz's rule the intermediate binomial coefficients vanish. It commutes with D.

- Write D^p X = Y·P(X), with deg P ≤ (p − 1)/2 < p.
- Apply D^p to Y² = f(X). This gives 2Y·D^pY = f′(X)·Y·P, so D^p Y = f′P/2.
- Now D(D^p X) = D^p(D X) = 2D^p Y = f′P. The left side is D(Y·P) = f′P + 2fP′.
- Hence fP′ = 0, so P′ = 0. Since deg P < p, P is a constant, say P = 2c.
- Therefore **D^p = c·D** on F_p[X, Y]/(Y² − f).

This is the argument of the outline's Prop. 6.4 for sl, transplanted to ℘. By a classical result, c is the Hasse
invariant: the coefficient of X^{p−1} in f(X)^{(p−1)/2}.

**Consequence.** For n ≥ 1, J_{n+p−1} = (D^{n−1}D^p ℘)(point) ≡ c·J_n (mod p). The same holds at every point, so it
holds for every twist.

- **Split p:** c ≠ 0, and divisibility depends only on n mod (p − 1).
- **Inert p:** c = 0. Here J_{n+p−1} ≡ 0, which is the first layer of forced inert divisibility.

## Step 2. A jet is the Galois component of the logarithm of an elliptic unit

**The units.** Let A and B be the q-torsion classes with χ_q = +1 and −1. Put

    R_χ(x) = ∏_{c ∈ A/±} (1 − x_c/x) / ∏_{c ∈ B/±} (1 − x_c/x),        x_c = ℘(w_c),

and for the untwisted case, with two auxiliary primes 3 and 7,

    R_U(x) = Π_7(x)⁸ / Π_3(x)⁴⁸,        Π_q(x) = ∏_{c ∈ (E[q]∖0)/±} (1 − x_c/x).

**Sigma-function form.** From ℘(z) − ℘(w) = −σ(z+w)σ(z−w)/(σ(z)²σ(w)²), each factor 1 − x_c/x is, up to constants and
a power of x, σ(z + w_c)σ(z − w_c)/σ(z)². In R_χ the σ(z) factors cancel because |A| = |B|. In R_U they cancel because
8·48 = 48·8. So:

- log R_χ(x(z)) = Σ_c χ_q(c)·log σ(z + w_c) + const;
- log R_U(x(z)) = 8[log σ(7z) − 49 log σ(z)] − 48[log σ(3z) − 9 log σ(z)] + const.

Using (log σ)″ = −℘, for k ≥ 3:

    δ_k(R) := d^k/dz^k log R |_{z=0} = −T_{q,k−2}                          (twisted)
    δ_k(R_U) = F_k·U_{k−2},   F_k = 8(49 − 7^k) − 48(9 − 3^k)               (untwisted)

In the untwisted case the singular parts cancel, by the same balance.

**Evaluation at 𝔭-torsion.** Let P be a nonzero point of E[𝔭], and put u = R(x(P)). Then:

- u lies in the field K(x(P)) (times K(√q) for a twist). That field is abelian over K with group (O/𝔭)^×/±1, and
  totally ramified at 𝔭 with e = (p − 1)/2.
- Since x(P) has a pole at the prime 𝔔 | 𝔭 while the x_c are integral there, u ≡ 1 (mod 𝔔). The constant factors
  only touch the trivial character.

**The formal group.** E has ordinary reduction at 𝔭, so its formal group over Z_p is a Lubin–Tate group of height 1.
By Lubin–Tate theory there is a coordinate S = T + O(T^p) in which [ζ]S = ζS for every ζ ∈ μ_{p−1}.

- The Galois element σ_a, for a ∈ (O/𝔭)^×, acts on the parameter π := S(P) by π ↦ [a]π = ω(a)π.
- Expand log R = Σ_j c_j S^j. Then log u = Σ_j c_j π^j.
- The ω^k-component is e_k(log u) = Σ_{j ≡ k (p−1)} c_j π^j.
- Modulo p𝔔 (valuation 1 + 2/(p−1)), only j = k survives when 1 ≤ k ≤ p − 1.
- Since S = z + O(z^p), for k < p the coefficient c_k is δ_k/k!.

Therefore

    e_k(log u) ≡ (δ_k / k!)·π^k   (mod p𝔔),     π^k = ϖ_𝔔^{k/2}(1 + O(ϖ_𝔔)),   ϖ_𝔔 := 1/x(P),

because T² = x²/y² = ϖ/(1 − ϖ²). This is the first-layer Coates–Wiles explicit reciprocity law. In this
special case it needs only Lubin–Tate linearisation.

**The criterion.** Since log : U¹ → 𝔔 is an isomorphism here (e < p − 1), it follows that:

> **p divides the jet in class k ⟺ δ_k ≡ 0 (mod p) ⟺ the ω^k-component of the elliptic unit u is a local p-th power
> at 𝔔.**

## Step 3. From elliptic units to all units

Over an abelian extension F of an imaginary quadratic field, the index of the elliptic units in the full unit group
equals the class number h_F, up to a bounded factor prime to p for p ≥ 5. This is the class number formula for
elliptic units (Robert, Gillard, Rubin). The index is moreover componentwise, for each p-adic character, by Rubin's
work on the main conjecture.

So whenever p ∤ h_F, the ω^k-components of the elliptic units and of all units agree p-adically. That is TWC-2's
observation: every field had h = 1, and the deficiency of all units matched the bad classes. If p | h_F, the
class-group component would add to the count. This is the Bernoulli/irregular-prime mechanism, which did not occur in
the fields tested.

## Step 4. Why the bad primes look random, and why a twist moves them

**Randomness.** By Step 2, "bad at (p, k)" means c_k ≡ 0 mod p, where c_k is a p-adic integer built from global data:
torsion values on E. Nothing forces it to vanish. Heuristically each eigencomponent vanishes with probability about
1/p. That gives about (p − 1)/4 classes × 1/p ≈ 1/4 bad classes per split prime, which TWC-1 observed (S2).

**Twists.** A twist replaces u by a unit built from a different set of torsion points, A versus B, cut by χ_q, living
in a different field. Its c_k is a different p-adic number, so it vanishes at different (p, k). Nothing correlates them
in general.

**What the derivation says about 109.** U and T7 share both bad classes at 109. By Step 2 this means that both
the Π_3·Π_7 unit and the A/B-split unit of the 7-torsion have vanishing c_k for k = 64 and 100. Given U ≡ 0, it is
equivalent to the A-half and the B-half of the 7-torsion each having vanishing jets on their own. The derivation does
not explain why. It does make the question precise: it is a statement about two specific units of K(E[𝔭], E[7]),
with 𝔭 | 109.

## What this means for the proof

The obstruction that Theorem C must control at each prime is, at this finite level, exactly "some global (elliptic)
unit is locally a p-th power in some eigencomponent, or p divides a class number". Those are the two pieces of a Selmer
group. A single object cannot be guaranteed free of both at every prime, because each event happens with probability
about 1/p, independently. So the proof (a) chooses a twist for each prime and (b) bounds the total over all primes with
Euler systems, the elliptic-unit machinery in families. The toy model shows (a) directly and (b) in its simplest form.
