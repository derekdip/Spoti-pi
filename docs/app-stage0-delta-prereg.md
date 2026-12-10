# Applications Stage 0 #8: "only process the difference" — delta inference for language-model decoding (pre-registration)

Written before any model is run.

## Question
- During token-by-token decoding, every linear layer computes y_t = W x_t + b. Its cost is dominated by
  loading W, so the fraction of W's input columns that must be touched is a proxy for memory traffic and FLOPs.
- Two ways to skip columns:
  - **V (value sparsity, the known baseline; cf. TEAL and other activation-sparsity methods):** zero the
    entries of x_t with |x_i| < τ. Only the surviving columns of W are used.
  - **D (delta, "process only the difference"; the delta-network idea):** keep a per-layer reference x_ref and
    output y_ref. Apply only the entries of Δ = x_t − x_ref with |Δ_i| > τ:
    y_t = y_ref + W Δ_masked. Then update x_ref and y_ref on the applied entries. Each layer's error per
    entry stays bounded by τ.
- **Question: at equal quality loss, does D touch fewer columns than V?** That is, is the *change* between
  consecutive tokens sparser than the activation itself?

## Setup
**Models:** GPT-2 small (124M) and Pythia-160M.

**Text:** the first 2048 tokens of the WikiText-2 raw test split, as 4 independent windows of 512 tokens.
State resets at each window.

**Layers:** every linear layer in attention and MLP blocks (QKV, attention output, MLP in and out). Embeddings
and the LM head stay dense.

**Sweep:** τ is a single relative threshold per method, scaled per layer by the RMS of that layer's input
(measured on one calibration window that is excluded from evaluation). Eight τ values per method.

**Measured per run:**
- perplexity;
- density, i.e. the mean fraction of input columns touched, weighted by layer size.

## Checks
**C0 (exactness).** At τ = 0, both methods reproduce dense perplexity to 10⁻⁴ relative.

**C1 (decides GO).** Interpolate density at **+2% perplexity** for each method and model. GO requires:
- density(D) ≤ 0.7 × density(V) on **both** models, i.e. at least 30% fewer columns at equal quality.

**C2 (report).**
- Density at +1% and +5% perplexity.
- Per-layer-type breakdown: which layers have temporally redundant inputs.

**C3 (literature).** Delta or temporal-difference inference for transformer *decoding*. Known related work:
Eventful Transformers for video, DeltaCNN for video, delta networks for RNNs.

## Prediction
**C1 fails.**
- Residual-stream inputs share a few large, nearly constant directions ("massive activations"). D removes
  them, but V keeps few of those anyway.
- The MLP's intermediate activations are token-specific, so their changes are no sparser than their values.
- I expect D to be at best on par overall, and better only for a few layer types.
- **Prior on GO: 20%.**

## Addendum, written before any result of the main runs had been seen: "negative space" arms
Suggestion from the user: treat the computation as negative space. Process only what departs from a shared
background, and get the background for free. Both arms below are pre-registered here and run after the main
sweep, on the same models, text and τ grid.

**M (background = calibration mean).**
- x = μ + (x − μ), where μ is the per-layer mean input on the calibration window.
- Wμ is precomputed once. Only the entries with |x_i − μ_i| > τ are applied.
- This removes the constant "massive activation" directions for free.

**P (background = prediction).**
- The reference is an exponential moving average of past inputs, x̂_t = (1−λ)·x̂_{t−1} + λ·x_{t−1} with λ = 0.3.
- Only the surprise x_t − x̂_t is applied, entries with |·| > τ, with y = W x̂_t + W·(masked surprise).
- **Caveat:** W x̂_t must be maintained. Because x̂ is a linear filter of the *applied* inputs, it can be
  updated from the already-computed outputs at zero extra column cost.
- D is the case where the prediction is the last applied input.

**Same criterion as C1.** Density at +2% perplexity at most 0.7 × V's, on both models.

**Prediction.**
- M beats V modestly, 10–25% fewer columns, and does not reach the 30% bar on both models.
- P sits between M and D.
- Prior that either reaches GO: 25%.
