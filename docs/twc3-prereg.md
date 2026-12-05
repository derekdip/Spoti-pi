# TWC-3: checking the derivation's exact predictions. Predictions (before the code runs)

The derivation is in `docs/twc3-derivation.md`. It makes two exact, falsifiable predictions, constants included.

## V1: the Hasse identity (Step 1)

For every prime 5 ≤ p ≤ 400, compute D^p X in F_p[X, Y]/(Y² − X³ + X), with D X = 2Y and D Y = 3X² − 1, by the
recursion D^{2r+1}X = Y·Q_r(X).

**Prediction:** Q_{(p−1)/2} ≡ 2c_p, a constant, where c_p is the coefficient of X^{p−1} in (X³ − X)^{(p−1)/2}. Also
c_p ≡ 0 if and only if p ≡ 3 (mod 4).

## V2: the explicit reciprocity identity (Step 2)

**Primes:** split p ∈ {13, 17, 29, 37, 41, 53, 61}.

**Units:**
- twisted R_χ for q ∈ {3, 7, 11};
- untwisted R_U = Π_7⁸/Π_3⁴⁸.

**Construction.**
- Build the kernel polynomial of 𝔭 = idealprimedec(Q(i), p)[1] = (π_𝔭) numerically, as ∏_{c=1}^{(p−1)/2}(X − ℘(cϖ/π_𝔭)).
- Recognise p·(its coefficients) as Gaussian integers.
- Check that it divides the p-division polynomial.
- Work in N = K(x_P), and in the prime 𝔔 | p with v_𝔔(x_P) = −1 and e = (p − 1)/2.

**The logarithm.** With ϖ = 1/x_P:

- L′ = −Σ_{m=1}^{e} (b_m/m)ϖ^m for a twist, where Σ_{c∈A/±} x_c^m − Σ_{c∈B/±} x_c^m = b_m√q;
- L = −Σ_m (8s_m(ψ₇) − 48s_m(ψ₃))/m·ϖ^m for U.

Here s_m are power sums of the roots of the factors, which are exact. This L or L′ equals log u, or log u divided by
√q, modulo 𝔔^{e+1}.

**Projection.** E_k = Σ_{σ ∈ Gal(N/K)} λ(σ)^{−k/2} σ(L), with λ(σ) = σ(ϖ)/ϖ mod 𝔔 ∈ F_p^×. This is computed for every
even k with 4 ≤ k ≤ p − 3.

**Predictions** (from e_k(log u) ≡ (δ_k/k!)π^k, |G| = (p − 1)/2 ≡ −1/2):

| id | statement | prediction |
|---|---|---|
| V2a | E_k ≡ 0 mod 𝔔^{k/2} (no digits below ϖ^{k/2}), for every case | pass |
| V2b | twist: the leading digit ℓ_k (coefficient of ϖ^{k/2}) satisfies ℓ_k·k! ≡ B_{k−2}/2 (mod p), where T_{q,k−2} = B_{k−2}√q is the TWC-1 jet | pass, for all k |
| V2c | untwisted: ℓ_k·k! ≡ −F_k·U_{k−2}/2 (mod p), F_k = 8(49 − 7^k) − 48(9 − 3^k) | pass, for all k |
| V2d | consequently ℓ_k ≡ 0 exactly at the bad classes of TWC-1 (for k ≡ 2 mod 4 both sides vanish identically) | pass |

V2b and V2c are exact congruences, with **no fitted constant**. They predict the residue of every leading digit mod p,
not only whether it vanishes. A sign or factor error in the derivation would show up as a constant mismatch. Such an
error is reported as found, not corrected silently.
