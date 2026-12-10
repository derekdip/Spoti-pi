# Applications Stage 0 #4: Farey/Sturmian LC-ladder filters and the Markoff cubic (pre-registration)

Written before any filter computation.

## Setting
**Sections.** A lossless LC section is a series inductor L followed by a shunt capacitor C. At angular
frequency ω its (V, I) transfer matrix is

  M = [[1, jωL], [0, 1]] · [[1, 0], [jωC, 1]],   det M = 1,   tr M = 2 − ω²LC.

**Chains.** Two section types, A and B. The chain with a fraction α of B sections follows the Sturmian
(Christoffel) word of slope α; Fibonacci is the case α = 1/φ².
- Each periodic chain built from the Christoffel word of a rational p/q is one curve m = (#A, #B) of the
  Farey tree.
- Its trace c = tr(M_word) obeys the Vieta rule, and the Fricke sum is conserved:
  X² + Y² + Z² − XYZ = μ := 2 + tr[M_A, M_B].
  (Overall signs: use −M if traces are negative; μ is unchanged.)

**Attenuation.** The attenuation per section of the chain of slope α is the Lyapunov exponent
γ(α) = N(1−α, α). Here N is the stable norm of the tree, with N(word) = arccosh(|c|/2) per word.
- From `poc/farey/general.py`: ∇N jumps by g·(−q_B, p_A) at each rational, with
  g = log((c² − μ)/(c² − 4)).
- **Prediction (a physical statement):** γ′(α) jumps by (#A + #B)·g at α₀ = #B/(#A + #B).
- So attenuation as a function of composition has a kink at every rational composition, with a size we can
  compute.

## Checks
**C0 (structure).** On 20 random (L_A, C_A, L_B, C_B, ω):
- (a) Traces of the actual matrix products of Christoffel words, to depth 12, satisfy the Vieta rule, and
  the Fricke sum is constant. Relative error < 10⁻⁹.
- (b) **Prediction:** μ ≥ 4 for every lossless real LC pair. This is the Kohmoto–Kadanoff–Tang side
  (I = (μ−4)/4 ≥ 0). It is *not* the Fuchsian side, μ ≤ 0, where our torus identities were proved.
- Derive μ in closed form with sympy and report it.
- If μ < 4 ever occurs, record it.

**C1 (gap law holds for physical filters).** Use 2 parameter sets × 2 frequencies, each in the all-escape
regime: −M_A and −M_B have traces > 2 and every word trace to depth 15 is > 2. At α₀ ∈ {1/2, 1/3, 2/5}:
- (a) **One-sided slopes.** Compute γ′(α₀±) from exact periodic approximants along the two fans: matrix
  products, Richardson-extrapolated. The jump must equal (#A + #B)·g to relative error < 10⁻⁴ in 12/12 cases.
- (b) **Independent physics check.** The direct long-chain Lyapunov exponent at α = 1/φ² (Fibonacci),
  from 2·10⁶ sections, must agree with N(1−α, α) from convergents to relative error < 10⁻³.

**C2 (application value: decides GO).** Filter designers care about passbands and band edges.
**GO iff both** of the following hold:
- (a) The kink law still holds (C1a tolerance relaxed to 1%) at a frequency in the *mixed* regime, where
  some approximant up to depth 10 has |tr| < 2 (a passband). Test at α₀ = 1/2 and 1/3, frequency chosen
  just below the first band of the Fibonacci chain.
- (b) The literature pass does not find the kink law for Sturmian/Fibonacci transfer-matrix chains.

**Prediction: C0 and C1 pass and C2(a) fails.** The fan argument needs geometric growth along every fan,
which breaks once any approximant is in a passband. So the result would be a correct physical reading
(composition-kinks of deep-stopband attenuation) with no design leverage. **Prior on GO: 15%.**
