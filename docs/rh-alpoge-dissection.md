# Dissecting the Alpöge-Claude argument for RH, and where this repository could touch it

## Sources

- **Rubinstein et al., "The Alpöge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function"**
  (v2, 22 Nov 2026, 265 pp.). The main source here. Its own scope note: the main inequality (M) is quoted from the
  Lean development and not proved in the text.
- **R. Zhang, "A preliminary note on Alpöge's proposed proof of GRH"** (IHES, 76 pp.).
- **The Wikipedia article on the proof.**
- **Alpöge's announcement:** alpo.ge/remark.pdf. Not read here; Rubinstein §I.9 maps its twenty steps.

Nothing below is our own verification of the proof. The Lean development is what certifies it; these are expositions
of it.

## The argument in one line

It is Chebyshev's prime-counting argument, run with a far better "integer". A nonzero integer divisible by p^{e_p} has
Σ e_p log p ≤ log|N|. If the divisibility exponents are made to equal the smoothed prime-power weights of
G(x) = Σ Λ(n)(x/n − 1)_+ − x log x + (1+γ)x, and the size is known through its linear term, the comparison gives
G(x) ≤ x^{1/2+ε}. A Landau-type lemma then turns that one-sided bound into "no zeros right of 1/2".

## The eight steps (Rubinstein §I.0)

| step | what it does | source of the mathematics | new? |
|---|---|---|---|
| 1 | One-sided bound G(x) ≤ x^{1/2+ε} on intervals [Y, Y^{3/2}] implies RH | Landau's theorem on Mellin transforms of one-signed functions; Kaczorowski–Pintz | classical |
| 2 | Chebyshev's principle for lattices: divisibility against size, via e log p ≤ log‖T‖ + μ_max(M) − μ(L) | Bost slope inequality; Stuhler–Grayson filtration | the use is new |
| 3 | Divisibility without floor functions: a-th derivatives of CM functions gain a(1/p + 1/p^3 + …) at inert primes, nothing at split primes | Lubin–Tate and Honda (height-two formal groups); Deuring | the core trick |
| 4 | Size through the linear term: squared Gaussian norm ‖z^a‖² = a!, with periods (Chowla–Selberg) | Fock/Bargmann space; Siegel–Weil; Rallis inner product; mass formula | assembly is new |
| 5 | Denominators: the lattices are glued prime by prime by twisting the lifts with characters | seesaw identity; Galois representations, Iwasawa theory, Selmer bounds | heaviest input |
| 6 | Rank: many lifts whose images fill the target, shown by a second moment | relative trace formula; a linear-algebra lemma | |
| 7 | Balance: the chain of m theta lifts gives end error x/m and accumulated error m, so m ≈ √x; this is where 1/2 comes from | (a cost of m² would give only Re s < 2/3) | the key new idea |
| 8 | From inert primes to all primes: a table of residue classes, averaged; auxiliary primes q and d | zero-density estimates; Thorner–Zaman; Behrend sets | classical, re-engineered |

## Stepanov's idea, transplanted

- **In Stepanov's proof for curves over finite fields:** an auxiliary polynomial vanishes to order m at every point
  to be counted. Then (number of points) × m ≤ degree.
- **Here:** "vanishing to order m" becomes divisibility of a matrix by p^e. Theta lifts between definite unitary
  groups are, in the definite case, integer matrices indexed by lattice classes in a genus, with entries that are
  derivatives of theta series. Composing m lifts multiplies the matrices, so the p-adic exponents add, like
  multiplicities. That is the "chain of theta lifts of length about √X".

## Step 3 in its simplest case, reproduced here

`poc/stepanov/lemniscate.py` computes A_n = sl^{(n)}(0) for the lemniscate sine, a curve with CM by Z[i], exactly in
integers from sl'' = −2 sl³. Every claim in Rubinstein §I.3 that we checked holds:

- A_17 = 21224560896 = 2^8 · 3^6 · 7^2 · 11 · 211.
- For n ≤ 401 and every inert prime p < 60, v_p(A_n) ≥ ⌊np/(p²−1)⌋, with 0 violations.
- The split primes 5 and 13 divide no A_n with n ≤ 1950, yet 157 (also split) divides A_101.
- v_3(A_1945) = 734 against the prediction 729.375, an excess of 4.625, as stated.
- Defect D3: log|A_101| = 306.8, while the inert-prime divisibility accounts for 167.7. Chebyshev's inequality is
  true but off by a factor of two. The real proof repairs this with squared Gaussian norms of theta lifts.

## Where this repository could touch it (ranked, honestly)

1. **The chain mechanism in the smallest definite case: a possible lab.** In the definite case a theta lift is an
   integer matrix over the lattice classes of a genus. A chain is a long product of such matrices, in which
   divisibility adds and denominators cost. This repository's exact long-product machinery fits that shape: the
   SL2(Z) γ·h camera, jumped descent by matrix powers, and the universal-Euclid monoid. A toy could measure the
   divisibility gain against the denominator cost as m grows, in a case small enough to enumerate: Brandt matrices
   of a definite quaternion order, or rank-2 Hermitian lattices over Z[i]. It would illustrate step 7, not prove
   anything.
2. **The floor-function problem (step 3's motive) is Farey territory.** The information about ψ(x) − x lies in
   Σ Λ(r){n/r}, which is the kind of fractional-part sum whose Farey version is the Franel–Landau equivalent of RH.
   Our exact Farey enumeration computes such sums exactly. Interesting for exposition; the proof removes the floors
   with the huge weight b and does not use Farey sequences.
3. **Z[i] and the Pythagorean thread.** The simplest CM curve is the lemniscate, with CM by Z[i]. Its inert primes,
   p ≡ 3 mod 4, are exactly the primes that are never a sum of two squares, so they never divide the hypotenuse of a
   primitive Pythagorean triple. The user's earliest research log started from Pythagorean structure. The link is
   thematic, not technical.
4. **No contact:** Markoff and McShane (real-quadratic, closed geodesics), the stable norm, moiré, and the tree
   encodings. The proof is about imaginary-quadratic CM, unitary groups and heights.
