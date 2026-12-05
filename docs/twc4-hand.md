# The sporadic-prime results, by hand

TWC-3 checked the derivation by machine. This note asks how much of the observed behaviour follows by pencil and
paper, with no field computations.

Each claim below was derived first and then checked by `poc/stepanov/twc4_handcheck.py`, over all split p < 1000
(output in `twc4_handcheck.log`). The checks are labelled H1–H3. "By hand" means: elementary algebra, Fermat, Wilson,
and one classical congruence (Gauss).

Summary:

- **Everything except *which* classes are sporadic** has a closed form. That covers the periodicity, the forced zeros,
  the denominators, the Hasse constant and the auxiliary-factor zeros.
- **The sporadic classes themselves** reduce to whether one explicit rational number is 0 mod p. That number can be
  computed by hand, in a short table, but not predicted. That is the same status as irregular primes for Bernoulli
  numbers.

## 1. The forced zeros: k ≡ 2 (mod 4)

Since ℘(iz) = −℘(z), write ℘ − z⁻² = Σ c_m z^m. Then i^m c_m = −c_m, so c_m = 0 unless m ≡ 2 (mod 4). So U_n = 0
unless n ≡ 2 (mod 4), that is, unless k = n + 2 ≡ 0 (mod 4).

For a twist, χ_q(ic) = (N(ic)/q) = χ_q(c), so the twisted sums have the same symmetry.

**Consequence.** Half of all classes vanish identically, for every p. These were all the "zero classes" at k ≡ 2
mod 4 in TWC-3.

## 2. The Hasse constant in closed form

c_p is the coefficient of x^{p−1} in (x³ − x)^m, with m = (p − 1)/2. A term of the expansion is
binom(m, i)·x^{3i}·(−x)^{m−i}, of degree m + 2i. Setting m + 2i = 2m gives i = m/2.

- **p ≡ 3 (mod 4).** m is odd, so no such i exists and c_p = 0. This is the inert case: J_{n+p−1} ≡ 0, the forced
  inert divisibility.
- **p ≡ 1 (mod 4).** c_p = (−1)^{m/2}·binom(m, m/2).

**Gauss's congruence** (1828): binom((p−1)/2, (p−1)/4) ≡ 2a (mod p), where p = a² + b² and a ≡ 1 (mod 4). Hence

    c_p ≡ (−1)^{(p−1)/4} · 2a (mod p).                                  [H1: 80/80]

Since 0 < |2a| < p, c_p ≢ 0. So **every split prime has a nonzero Hasse invariant, and the period-(p − 1) law
J_{n+p−1} ≡ c_p J_n is never degenerate.** No computer is needed for this.

Examples:

- p = 13 = (−3)² + 2²: c = −(−6) = 6.
- p = 37 = 1² + 6²: c = −2.
- p = 61 = 5² + 6²: c = −10.

These agree with TWC-3's V1 column.

## 3. The split denominators: a Hurwitz-type theorem in one line

The invariant differential is ω = dx/2y = Σ a_j T^{j−1} dT, with T = −x/y. Its coefficient a_p is ≡ c_p (mod p),
which is the classical form of the Hasse invariant. So:

- The logarithm z = Σ a_j T^j/j first has a p in a denominator at j = p.
- Invert the logarithm: T = z − (a_p/p)z^p + (p-integral terms of degree < p) + ….
- Substitute into x = T⁻²(1 + integral series in T). Only the T⁻² term can reach z^{p−3}. It contributes

      z⁻²(1 − (a_p/p)z^{p−1})⁻² = z⁻² + (2a_p/p)·z^{p−3} + … .

So the coefficient of z^{p−3} in ℘ − z⁻² is 2c_p/p plus a p-integral number. Multiply by (p − 3)!. By Wilson's
theorem, (p − 3)! ≡ −1/2 (mod p). Hence

    p·U_{p−3} ≡ −c_p ≡ (−1)^{(p+3)/4}·2a (mod p).                       [H2: 80/80]

**Consequences.**

- Every split p appears in a denominator of U exactly in the class k = p − 1, which is the trivial character.
- No twist has this denominator: the pole cancels in Σ χ(c).

This explains TWC-1's "U has split denominators, the twists do not". It is the lemniscatic analogue of
von Staudt–Clausen, and is Hurwitz's 1899 theorem in this normalization.

## 4. The auxiliary-factor zeros (the V2d failures), predicted by hand

R_U carries the factor F_k = 8(49 − 7^k) − 48(9 − 3^k).

**The mechanism.** Suppose 3 and 7 are both squares mod p, and take k − 2 = (p − 1)/2. Then by Euler's criterion
3^{k−2} ≡ 7^{k−2} ≡ 1, so 3^k ≡ 9 and 7^k ≡ 49. Both brackets vanish, so F_k ≡ 0.                [H3: 14/14]

The class is visible, that is k ≡ 0 (mod 4), when p ≡ 5 (mod 8). Combining the conditions gives p ≡ 13 (mod 24) and
p ≡ 1, 2 or 4 (mod 7). The first such primes are **37**, 109, 277, ….

**p = 37, worked by hand.** 37 ≡ 1 (mod 12), so 3 is a square. 37 ≡ 2 (mod 7), so 7 is a square. Hence
F_20 = 8(49 − 49) − 48(9 − 9) ≡ 0. That is exactly TWC-3's anomaly at (37, k = 20).

**p = 53 is a different, accidental case.** Neither bracket vanishes, but they cancel:

- 7^20 ≡ 24 and 3^20 ≡ 49, by repeated squaring;
- F_20 = 8·25 − 48·(−40) = 2120 = 40·53 ≡ 0.

So the derivation predicts one of the two V2d anomalies structurally. The other is an accident of the chosen auxiliary
primes 3 and 7, also checkable by hand in four lines.

## 5. A sporadic prime by hand: 61 | U₃₄

**Setup.** Write ℘ − z⁻² = Σ b_k z^{2k}. Then the differential equation ℘″ = 6℘² − g₂/2, with g₂ = 4, gives

    b₁ = 1/5,  b₂ = 0,   b_k = 3/((2k + 3)(k − 2)) · Σ_{j=1}^{k−2} b_j b_{k−1−j}.

Also b_k = 0 for even k, by §1. For k ≤ 17 the prefactor's denominator is prime to 61, so the whole recursion can be
run in F₆₁. Each line is a few multiplications.

**First step.** b₃ = (3/9)·b₁² = 1/75. Since 75 ≡ 14 and 14·48 = 672 = 11·61 + 1, b₃ ≡ 48.

**The table** (k odd, values mod 61):

| k | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
|---|---|---|---|---|---|---|---|---|---|
| b_k mod 61 | 49 | 48 | 24 | 33 | 57 | 39 | 13 | 58 | **0** |

**Conclusion.** b₁₇ ≡ 0, so 61 | U₃₄ = 34!·b₁₇. By the period law (§2, with c₆₁ ≢ 0), 61 then divides U_n for every
n ≡ 34 (mod 60). That is exactly TWC-1's sporadic class for U at 61 (n = 34, 94, 154, …).

By TWC-3's Step 2 it is also the statement that the ω³⁶-part of the 3/7 elliptic unit of Q(i)(E[𝔭]) is a 61st power
locally. Here 𝔭 | 61, and k = 36 since F₃₆ ≢ 0 mod 61.

**The twisted sporadic primes work the same way.** Take T3 at (37, k = 28): the 3-torsion x-values satisfy
x² = (3 ± 2√3)/3, and √3 exists in F₃₇ (since 37 ≡ 1 mod 12). So the check is a power-sum calculation in F₃₇. It is
longer, through a degree-14 polynomial P₂₆, but just as elementary.

## 6. What cannot be done by hand, and why

There is no formula that says *in advance* that b₁₇ ≡ 0 mod 61. This is exactly like Kummer's criterion: p is
irregular iff p divides some B_k with k ≤ p − 3. Nobody can predict irregular primes; it is not even known that
infinitely many *regular* primes exist.

The derivation turns "61 is sporadic for U" into "a specific p-adic unit is a p-th power in one eigenspace". That
explains what the event *is* and why it moves under twisting. It cannot explain *where* it happens, because
nothing in the structure forces that unit's residue to be 0 or not. The heuristic ≈ 1/p per class (≈ 1/4 of split
primes affected) is the most one can say, and it matched TWC-1.

The 109 coincidence (U and T7 sharing classes) stays in this unpredictable category. Note that 109 is on the §4 list,
but that is about F_k (at k = 56), not about the jets that TWC-1 measured, so it does not explain the coincidence.
