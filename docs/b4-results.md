# B4-1 results: the twisted example of hypothesis (B) reproduces exactly, and the twist is what makes it work

- **Predictions:** `docs/b4-prereg.md`, committed at `d9b04bc` before the code ran.
- **Code and output:** `poc/stepanov/b4.py`, `b4.log`, `b4.json`; the post-hoc extension is `b4_ext.py` and
  `b4_ext.log`.
- **Arithmetic:** exact Gaussian-rational arithmetic throughout, starting from the integer recursion for the
  lemniscate sine.
- **Sanity check:** the series starts m(z) = −(5c/12) z^4 + …, as the explainer states.

## Verdict

| id | check | result | |
|---|---|---|---|
| E1 | ℓ = 3, c = −i: one-variable test integral to N = 170 | no non-integral coefficient | pass |
| E2 | ℓ = 7, c = −1−i: to N = 150 | none | pass |
| E3 | controls fail first at N = 10 (ℓ = 3) and N = 54 (ℓ = 7), with c = 1 or with L− | exactly N = 10 and N = 54, in all four controls | pass |
| E4 | ℓ = 3, c = −i: full three-variable exp(Δ1 β)∘L+ and exp(Δ2 β)∘L+ integral to total degree 20 (181 coefficients each) | none non-integral | pass |
| E5 | control c = 1, three variables | fails at total degree 12: monomials X Y² W⁹ (Δ1) and X Y W¹⁰ (Δ2) | pass |
| E6 | ℓ = 11, c = −i, to N = 250 | none | pass |

**Extension (post-hoc).**
- The one-variable test stays integral to N = 400 for (ℓ, c) = (3, −i), (7, −1−i), (11, −i), and (19, −i), which is
  new.
- The control c = 1 still fails at N = 10.
- The three-variable Δ1 test stays integral to total degree 28 (484 coefficients).

## What it shows

1. **The explainer's claims about the one example of hypothesis (B) check out independently,** including the exact
   degrees at which the controls fail. This is the "deepest local statement" of the argument, in its one worked
   instance.
2. **The twist c does all the work.** The same series with c = 1, or with the sign-alternating logarithm, loses
   integrality at degree ℓ² + 1 (N = 10 for ℓ = 3) or soon after (N = 54 for ℓ = 7).
   - The condition c^{(q−1)/4} ≡ −1 mod ℓ flips the sign in the functional equation of the curve's logarithm, so that
     it matches L+ with all signs +. That is Step 2 of Proposition Le22, the only place the condition is used.
   - Arithmetically, the twist moves the curve to the form whose formal group at ℓ is the Lubin–Tate group of L+.
3. **This is local integrality only.** (B4) is about the exponent factor exp(±β) written in the formal-group
   coordinate. The global Gaussian size of the argument's kernels is a separate property, from theta series of
   Hermitian lattices. Nothing here combines the two in one global function.

## Where the search stands

The proof's object is Θ = U(g(Z))·exp(±β): an entire Gaussian theta function whose expansion at an inert prime
factors as an integral series in the formal-group coordinate times exp(±β), with β satisfying (B). In Q(i) we now have:

| piece | status here |
|---|---|
| Gaussian size of a theta function | yes (LIN-1, T2 post-hoc fit: α ≈ 0.99) |
| (B) for a twisted β | yes, reproduced to degree 400 in one variable and 28 in three |
| one global function with both | not found |

The next question, and the one that would be new: is there a theta function of a rank-2 Hermitian lattice over Z[i],
twisted by c, whose local expansion at ℓ is U·exp(±β) with this β? A test would expand that theta function in the
coordinate g(Z) and check whether the quotient by exp(β) is integral.
