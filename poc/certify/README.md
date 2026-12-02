# certify: surplus certificates for best-first hierarchical refinement (exploratory)

`explore1.py`, `explore1.log`. Not preregistered.

**The certificate.** Take a leaf [a, b] on which f is convex or concave, a split point at fraction lam of the interval,
and the surplus s there (f minus the chord). The interpolation error on the leaf has one sign, is concave in absolute
value, and vanishes at both ends. So max error on the leaf <= |s| / min(lam, 1 - lam), and the global bound is the
maximum over the frontier. It costs nothing beyond the values best-first refinement already computes.

**Results** (best-first by |s| |J|, up to 256 nodes):
- **No violations** on any of the 7 functions under either split rule.
- **Tightness:**
  - midpoint (dyadic) splits: the bound is 1.5x the true error on the stable norm, and 2.0x on softplus, GELU and sin;
  - mediant (Farey) splits: 2.5-4.9x, because lopsided splits weaken the bound.
- **Stable-norm slice:** Farey nodes reach machine precision by about 32 nodes on the short-systole torus, against
  3e-12 at 128 nodes for dyadic. On the modular torus Farey reaches 4.7e-13 at 32 nodes, against 1.7e-6 for dyadic.
- **Activations:**
  - GELU on [-4, 4] reaches 4.5e-5 max error with 256 dyadic segments, certified at most 9e-5;
  - softplus is similar;
  - Farey is worse on both (3.5e-4).
- **sqrt(t):** the certificate/error ratio grows to 58. The leaves near 0 are narrower than the evaluation grid, so the
  grid underestimates the error there; the certificate does not.

The stable-norm slice is evaluated exactly: whole runs of equal Stern-Brocot moves are jumped by a 2x2 matrix power,
which keeps points like 1/2^40 at millisecond cost.
