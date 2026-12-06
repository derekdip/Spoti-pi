# TWC-15 pre-registration — a discretization (CKRS-type) law for how often the zeros occur

Committed **before** any primes above 200 000 are computed.
Frozen numbers: `poc/stepanov/twc15_predictions.json`, from `twc15_predict.py`.

## Ingredients (measured, p < 1300; `twc15_scale.py`)
1. **Lattice.** |L(1,ψχ_j)·L(1,ψχ_j′)| = κ_F · |S_j S_j′| / p, with |S_j S_j′| / p^s = Y.
   - Y is an integer: 2^k times the odd number c.
   - For sl {7,11} the constant is exact: |L₇L₁₁| = 0.2148 · p^{−1/4} · Y at every prime tested.
   - For the s = 1/2 classes the relation also holds exactly (fit spread 0.000).
   - So L-value products lie on a lattice with spacing δ_p ∝ p^{s−1}.
   - Self-paired classes: |L_j|² ∝ p^{s−1}·Y, so |L_j| lives on a scale ∝ p^{(s−1)/2}.
2. **The central value lies on a line.** The dual of ψχ_j is its complex conjugate, so L(1)·ε^{−1/2} is real.
3. **Random-matrix density at 0.** For unitary characteristic polynomials, E|Z|^{2t} = G(1+t)²/G(1+2t)·N^{t²}.
   The first pole is at t = −1/2, so |Z| has density ≍ N^{1/4} at 0. Here N ∝ log p.

## The model
A zero means the L-value falls into the lattice cell at 0. Taking the Galois conjugates L_j and L_j′ as independent:

- **Self-paired** ({3}, {6}, {9}): P(zero) ≈ f(0)·δ_p^{1/2} ⇒ **P ∝ p^{−(1−s)/2} (log p)^{1/4}**.
- **Pair** ({1,5}, {2,10}, {4,8}, {7,11}): P(|X₁X₂| < δ) ≈ f(0)²·δ·log(1/δ) ⇒ **P ∝ p^{−(1−s)} (log p)^{3/2}**.

| Class | θ | γ |
|---|---|---|
| {7,11} | 1/4 | 3/2 |
| {2,10}, {4,8} | 1/2 | 3/2 |
| {1,5} | 3/4 | 3/2 |
| {9} | 1/8 | 1/4 |
| {6} | 1/4 | 1/4 |
| {3} | 3/8 | 1/4 |

The model has **one free parameter per (series, class)**, the amplitude A, fitted on p < 200 000.

**In-sample check** (already-seen data, so not evidence): the fixed exponents cost ΔNLL ≤ 1.6 against a free
power law in 9 of 10 fits. The exception is 1/sl {7,11}, at 3.7.

## Test
- **Data:** fresh primes 200 000 < p < 500 000 with p ≡ 1 mod 12 (5857 primes).
- **Computation:** zero sets from `twc11_zeros.py`, unchanged.
- **Validity checks**, reported first:
  - nonzero sums must fit integer Y to relative error < 1e-7 on a sample;
  - zero/non-zero separation must exceed 10⁴ in |S| relative to the threshold.

| Series, class | Test trials | Model E[zeros] | 95% Poisson interval | Free-θ fit E |
|---|---|---|---|---|
| sl {7,11} | 1464 | 95.3 | [77, 115] | 78.2 |
| 1/sl {7,11} | 1468 | 188.4 | [162, 216] | 161.7 |
| cl {7,11} | 2925 | 316.5 | [282, 352] | 290.2 |
| cl {2,10} | 5857 | 40.3 | [28, 53] | 48.6 |
| cl {4,8} | 5857 | 25.8 | [16, 36] | 28.3 |
| cl {9} | 2925 | 252.7 | [222, 284] | 258.9 |
| cl {6} | 5857 | 113.4 | [93, 135] | 142.2 |
| cl {3} | 2925 | 11.7 | [5, 19] | 12.4 |

## Criteria
- **M1:** the observed count lies in the model's 95% interval for at least 7 of the 8 rows.
  With 8 rows, about one miss is expected by chance.
- **M2:** summed over the 8 rows, the out-of-sample Poisson log-likelihood of the model is ≥ that of the
  free-θ fit. The model has fewer parameters, so this asks whether theory beats curve-fitting.
- **Outcomes:**
  - **pass:** M1 and M2;
  - **partial:** exactly one of them;
  - **fail:** neither.
- **Known risks:**
  - The regime is pre-asymptotic. Typical Y is only a few lattice units, so the "smooth density at 0"
    step is the weakest link.
  - Treating L_j and L_j′ as independent is an assumption.
