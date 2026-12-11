# Unified swap theorem: balancing changes the trace with the sign of μ − 4

Status: proof complete. Every algebraic identity below is checked symbolically for general exponent r. The assembly is checked against direct computation in `poc/ordering/unified/proof_assembly_check.py`.

## Statement

Let A, B ∈ SL₂(ℝ) be hyperbolic with positive traces and no common fixed point, and let μ = tr²A + tr²B + tr²AB − trA·trB·trAB. Assume the pair is crossing (μ < 4) or co-parallel (μ > 4 and tr AB > ½ trA·trB); parabolic limits are also allowed.

Let W = X·A·B·Y be a cyclic word and W' = X·B·A·Y the same word with one A moved past one B. Assume the move is *balancing*: in the paper's notation, P_x(ℓ) ≥ 1 for all ℓ, where x is the position of the B.

Then:
- sign(tr W' − tr W) = sign(μ − 4);
- tr W' = tr W only when W' is the reversal of W.

Corollary, for gcd(m, n) = 1, using the paper's chain lemma (lem:exist), which reaches the Christoffel word from any word by balancing moves:
- crossing pairs: Christoffel words uniquely *minimize* the trace (the paper's main theorem, now with a third proof);
- co-parallel pairs: they uniquely *maximize* it (Jørgensen–Smith), and the trace rises strictly along every balancing move.

## Proof

### 1. Normal form

Choose the basis (attracting eigenvector of B, attracting eigenvector of A), scale each matrix by a positive constant, and conjugate by a diagonal matrix. This gives

    A = [[x, 0], [1, 1]],   B = [[1, S], [0, y]],   0 < x, y ≤ 1.

Positive scalings multiply tr W by a constant that depends only on the letter counts, so they do not affect comparisons.

Put c = (1−x)(1−y), T = S − c and K = AB − BA. Then det K = −S·T, and det K has the sign of 4 − μ. Moreover tr AB − ½ trA·trB has the sign of S − c/2. Hence:

| Configuration | Range of S |
|---|---|
| crossing | 0 < S < c |
| co-parallel | S > c |
| anti-parallel | S < 0 |

(Checked numerically on 20,000 random pairs: `basis_sign_classification.py`.) In particular S > 0 in both cases of the theorem.

### 2. Pair form

    tr W' − tr W = −tr(K·M),   where M = Y·X.

Read M outward from the cut, in pairs (u_t, v_t) = (M_t, M_{L+1−t}), with a possible middle letter. Call a pair:
- E if its two letters are equal;
- g if it is (B, A);
- b if it is (A, B).

The balancing condition P_x(t+1) ≥ 1 gives #A(v_1..v_t) ≥ #A(u_1..u_t) for every t. That is a ballot condition: in every prefix, #g ≥ #b.

Write M = U·Z·V^rev, where Z is the middle (I or one letter), and define

    Q(M) = −tr(K M)/(S·T).

The claim is Q(M) ≥ 0, with equality only if every pair is E. Then tr W' − tr W = S·T·Q has the sign of T, hence of μ − 4.

### 3. Decomposition

A ballot sequence splits uniquely as

    σ = δ₀ g δ₁ g ⋯ g δ_k,

where each δᵢ is balanced (a Dyck word in g/b with E's interspersed) and the k displayed g's are unmatched.

For r ≥ 0 define the context functional

    Q_r(Z) = Q(Bʳ Z Aʳ),

and for a balanced frame δ with outer words (U_δ, V_δ):

    Ξ_{r,δ}(Z) = Q_r(U_δ Z V_δ^rev) − det(U_δ)·Q_r(Z).

Peeling the blocks from the outside in gives the exact identity

    Q(M) = Σ_r (∏_{r'<r} det U_{δ_{r'}}) · Ξ_{r,δ_r}(inner word) + (∏_r det U_{δ_r}) · Q_k(Z).

Every context that appears has the form gʳ.

Balanced frames are built from the elementary frames E_A, E_B and gb using two exact recursions:
- **Concatenation:** Ξ_{r,δ₁δ₂}(Z) = Ξ_{r,δ₁}(U₂ Z V₂^rev) + det(U₁)·Ξ_{r,δ₂}(Z).
- **Nesting:** Ξ_{r,gδ'b}(Z) = Ξ_{r+1,δ'}(A Z B) + det(U_{δ'})·Ξ_{r,gb}(Z).

### 4. Closed forms

All three elementary Ξ's are explicit linear forms in the entries of Z, with every coefficient a polynomial with nonnegative coefficients. Here [r]_v = 1 + v + ⋯ + v^{r−1}, and the entry z12 is written as S·ẑ12.

| Frame | z11 | ẑ12 | z21 | z22 |
|---|---|---|---|---|
| E_A | x^{r+1}[r]_y | S[r]_y[r+1]_x | 0 | [r]_y |
| E_B | [r]_x | 0 | S[r]_x[r+1]_y | y^{r+1}[r]_x |
| gb | S[r+1]_x[r+1]_y + x([r]_x + xʳ[r+1]_y) | S·y[r+1]_x[r+1]_y | S[r+1]_x[r+1]_y | y([r]_y + yʳ[r+1]_x) |

The base terms are:

    Q_k(I) = [k]_x[k]_y,   Q_k(A) = [k+1]_x[k]_y,   Q_k(B) = [k]_x[k+1]_y.

Every matrix W evaluated here is a product of the letters A and B, so its entries lie in ℕ[S, x, y] and its (1,2) entry is divisible by S. Therefore every term of the decomposition lies in ℕ[S, x, y], and so does Q.

### 5. Strictness

Suppose σ contains a g pair.
- If some g is unmatched (k ≥ 1), the base term ∏det·[k]·[k] is already positive.
- Otherwise some gb frame occurs, and its z22 coefficient is positive. Every word has a positive (2,2) entry, so that term is positive.

If σ has no g pair, the ballot condition rules out b pairs too, so every pair is E. Then M is a palindrome and W' is the reversal of W. ∎

## Remarks

- The identity Q ∈ ℕ[S, x, y] holds for all x, y > 0 and S > 0. It does not depend on the regime: the sign of μ − 4 enters only through the factor T.
- The parabolic limits x = 1 or y = 1 give T = S > 0, so balancing raises the trace. This covers Gao's parabolic "balanced" pairs at the level of traces.
- Earlier exploratory sections of docs/ordering-crossing-notes.md (the arc-count lemma, termwise F_j) are no longer needed for this result.
