# Applications Stage 0 #8: delta inference ("process only the difference") — report

Pre-registration: `docs/app-stage0-delta-prereg.md` (957eefb), plus the negative-space addendum (4ae6a3e),
written before any result. Code and logs are in `poc/delta/`:
- `delta_lm.py` runs V and D.
- `delta_ns.py` runs M and P.
- `analyze.py` interpolates density at a fixed perplexity cost.

**Verdict: NO-GO, as predicted.** No method reaches the 30% bar on either model. The best arm saves 6–11% of
columns relative to value sparsity at +2% perplexity. The one real signal is confined to a single layer type
(the attention output projection); see C2.

## C0 — exactness at τ = 0: PASS
The bar was 10⁻⁴ relative to dense perplexity on window 1.

| | V | D | M | P |
|---|---|---|---|---|
| GPT-2 | 0 | 2.0e-6 | 2.6e-7 | 1.1e-7 |
| Pythia-160m | 0 | 3.7e-6 | 3.5e-6 | 1.8e-5 |

The non-zero values are float32 accumulation drift in the y_ref + WΔ bookkeeping.

## C1 — density at +2% perplexity (decides GO): FAIL for D, M and P
Dense perplexity is 38.999 for GPT-2 and 36.203 for Pythia-160m. Density is the size-weighted fraction of
input columns touched, interpolated linearly between sweep points.

| model | target | V | D | M | P |
|---|---|---|---|---|---|
| GPT-2 | +1% | 0.783 | 0.773 (0.99×) | 0.860 (1.10×) | 0.729 (0.93×) |
| GPT-2 | **+2%** | **0.773** | **0.717 (0.93×)** | **0.828 (1.07×)** | **0.689 (0.89×)** |
| GPT-2 | +5% | 0.744 | 0.671 (0.90×) | 0.736 (0.99×) | 0.675 (0.91×) |
| Pythia | +1% | 0.955 | 0.913 (0.96×) | 0.908 (0.95×) | 0.933 (0.98×) |
| Pythia | **+2%** | **0.933** | **0.880 (0.94×)** | **0.876 (0.94×)** | **0.901 (0.97×)** |
| Pythia | +5% | 0.884 | 0.819 (0.93×) | 0.832 (0.94×) | 0.853 (0.97×) |

- The bar was ≤ 0.70× V on both models. The best results are P at 0.89× on GPT-2 and D or M at 0.94× on Pythia.
- **Caveat on GPT-2.** At small τ, perplexity *falls* below dense, by up to −1.6% for V and similarly for D
  and P. That is threshold regularisation on 2048 tokens, not a real gain. It makes the GPT-2 interpolation
  noisier; Pythia's curves are monotone.

**Against the addendum's predictions:**
- "M beats V by 10–25%": wrong. M is *worse* than V on GPT-2 (1.07×) and 6% better on Pythia.
- "P between M and D": holds on Pythia. On GPT-2, P is the best arm.

## C2 — per-layer breakdown at +2% (report)
**Pythia** (separate layer types):

| layer type | V | D | M | P |
|---|---|---|---|---|
| query_key_value (input = residual, after LayerNorm) | 0.911 | 0.913 | 0.852 | 0.899 |
| **dense (attention output → residual)** | **0.898** | **0.747** | 0.878 | 0.831 |
| dense_h_to_4h (MLP in) | 0.948 | 0.952 | 0.914 | 0.945 |
| dense_4h_to_h (MLP out, input = GELU output) | 0.943 | 0.817 | 0.856 | 0.876 |

**GPT-2.** Its `c_proj` merges the attention output and the MLP output. That merged group shows the same
pattern: V 0.790, D 0.591, P 0.589. For `c_attn` and `c_fc`, V is as good as or better than the delta arms.

**Reading.**
- **The temporally redundant input is the attention output.** It is a softmax-weighted average over all past
  values, so consecutive tokens' outputs overlap heavily. There, D touches 17% fewer columns than V (Pythia).
- The MLP output projection also gains (13%).
- Inputs coming straight from LayerNorm'd residuals (QKV, MLP in) gain nothing from deltas.
- **Exploratory, not run.** A per-layer hybrid would use D on the attention and MLP output projections and V
  elsewhere. Using the per-kind numbers above, it would land around 0.85–0.88× V. It is still well short of 0.7×.

## C3 — literature
Checked by a sub-agent; it opened the abs or HTML pages.

**No paper found** that thresholds deltas across consecutive *decoding tokens* in an LLM's linear layers and
compares against value sparsity. Nearest work:
- [Delta Networks](https://arxiv.org/abs/1612.05571) (RNNs). About 9× compute savings, but only with
  training; the naive, training-free version gives modest gains. This matches what we see.
- [DeltaCNN](https://arxiv.org/abs/2203.03996) and [Eventful Transformers](https://arxiv.org/abs/2308.13494)
  apply the idea to video frames, where temporal redundancy is large: 2–7× savings.
- [DeltaLLM / Delta-Key Sparse Attention](https://arxiv.org/abs/2507.19608) is training-free and deltas only
  the attention *keys*. It defers linear layers to TEAL-style value sparsity.
- [LoopDAS](https://arxiv.org/abs/2612.15005) (Dec 2026) is the closest mechanism. It takes deltas across
  *loop iterations of the same token* in looped LMs, and beats TEAL there (Ouro-2.6B at 60% sparsity:
  perplexity 8.94 with deltas vs 11.60 with value selection). In looped models consecutive states are nearly
  identical. Our result says consecutive *tokens* are not: the redundancy is a property of loop recursion,
  not of text.
- The value-sparsity baselines are [TEAL](https://arxiv.org/abs/2408.14690) (40–50% sparsity, minimal loss,
  Llama-scale) and [CATS](https://arxiv.org/abs/2404.08763). [SpAx](https://arxiv.org/abs/2610.02598) is
  value sparsity for offloaded weights, not deltas.

## What this says about the original question ("why does AI use more resources than a brain?")
- **The "only process the difference" principle buys little in today's transformers at the token level.** The
  input to most layers changes almost as much between consecutive tokens as it is large.
- The exception is the attention output, which is itself a running average.
- Event-driven efficiency of the brain-like or video-like kind needs inputs that change slowly. Text tokens,
  as the model represents them, do not.
- This is a small-model, training-free result (124M and 160M parameters, 2048 tokens). Training a model to
  make its deltas sparse, as delta networks do, is the untested lever.

## Process notes
- The queued waiter for the M/P runs died silently. That cost about 1¾ h of wall-clock time; I re-ran the
  arms directly.
- No result was seen before the addendum was written; the ordering is in the git history.
