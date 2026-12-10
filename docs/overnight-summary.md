# Overnight summary (2026-12-10)

## 1. Stage 0 #8 — "only process the difference" in LM decoding: NO-GO (as predicted)
Report: `docs/app-stage0-delta-report.md`.

**Setup.** GPT-2 and Pythia-160m, token-by-token decoding. For each method I measured how many weight columns
it must touch to stay within +2% perplexity.

| arm | GPT-2 vs value sparsity | Pythia vs value sparsity |
|---|---|---|
| D (delta vs last token) | 0.93× | 0.94× |
| M (negative space: background = mean) | 1.07× (worse) | 0.94× |
| P (negative space: background = prediction) | 0.89× (best) | 0.97× |

- The bar was 0.70×. Every arm misses it on both models.
- **Where the signal is.** The attention-output projection is the one place deltas pay off: 17% fewer columns
  on Pythia, and similar on GPT-2's merged `c_proj`. Attention output is a running average over the past, so it
  changes slowly. Layers fed from the residual stream gain nothing.
- **Literature.** No one seems to have published the token-to-token version. The closest, LoopDAS
  (Dec 2026), finds a big delta win, but across *loop iterations of one token*, where states really are nearly
  identical.
- **Answer to your question.** Consecutive text tokens are not redundant enough, inside the model, for
  brain-style event-driven savings without training for it.

## 2. Ordering theorem, crossing case (math, exploratory)
Notes: `docs/ordering-crossing-notes.md`.
- **Swap identity:** tr(X·AB·Y) − tr(X·BA·Y) = tr([A,B]·YX). Verified.
- **No spurious local extrema** under adjacent swaps in thousands of tested words. That supports
  "Christoffel = global min for 0 ≤ μ < 4", but I have no proof.
- One proof attempt, a joint-descent potential, fails on about 3% of words; recorded as such.
- **Verified from the paper text:** Jørgensen–Smith covers only the co-parallel maximum (μ > 4). The
  crossing-case *minimization* for 0 ≤ μ < 4 is not stated there. It may be new; a wider literature search is
  still needed.

## 3. Draft note
`docs/note-ladders-and-tori-draft.md` collects Stage 0 #4–#7 into one write-up:
- the LC-ladder ↔ one-holed-torus dictionary;
- the kink law;
- the ordering theorem;
- the drug-alternation closed form.

## 4. Blocked — needs you
**Drug real-data test.** The fitted non-genetic-resistance model I wanted is on bioRxiv, and www.biorxiv.org is
unreachable from this environment. Options:
1. allow that host;
2. paste the model or its parameters;
3. skip it.

## Scorecard so far (Applications Stage 0s)
| # | topic | verdict |
|---|---|---|
| 1 | DPP | NO-GO |
| 2 | lattice rules | NO-GO |
| 3 | spectral test | NO-GO |
| 4 | Sturmian filters | NO-GO |
| 5 | ordering principle | confirmed, NO-GO on novelty (crossing min possibly new) |
| 6 | drug alternation | **GO** |
| 7 | training order | NO-GO |
| 8 | delta inference | NO-GO |

The two leads worth pursuing are **#6, drug alternation** (GO, needs real data) and **the crossing-case
ordering theorem** (a possibly new math result).
