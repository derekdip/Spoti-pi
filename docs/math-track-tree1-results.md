# TREE-1 results: bounded (compact) tree encodings extrapolate to 511-node trees; hyperbolic ones break, not from numerics; normalising them rescues two tasks of three

- **Preregistration:** `docs/math-track-tree1-prereg.md`, frozen at commit `e0a7611`, unchanged.
- **Raw output:** `poc/results/tree1/*.json` (63 runs, seeds 1-3) and `tree1_run.log`.
- **Report:** `tree1_report.md`, the frozen scorer's output (`poc/treepe/score.py`).

## Verdict by the frozen bars (mean accuracy over 3 tasks and 3 seeds at depth 8; trained on depth <= 4)

| bar | prediction | result | |
|---|---|---|---|
| T1 compact >= 0.95 | pass | 0.987 | pass |
| T2 hyp64 at least 0.10 below compact | pass | 0.445 against 0.987 | pass |
| T3 hyp64 - hyp32 <= 0.05 | pass | -0.014 (float64 is slightly worse) | pass |
| T4 hypnorm within 0.02 of compact | uncertain | 0.845 against 0.987 | **fail** |
| T5 dist and seq below compact | pass | 0.687 and 0.303 | pass |

No run produced non-finite logits at any test depth.

## Accuracy at test depth 4 / 6 / 8 (mean over seeds)

| arm | parent | grandparent | sibling |
|---|---|---|---|
| none | 0.210 / 0.162 / 0.128 | 0.064 / 0.105 / 0.100 | 0.199 / 0.148 / 0.125 |
| seq | 0.547 / 0.516 / 0.430 | 0.400 / 0.296 / 0.257 | 0.378 / 0.295 / 0.221 |
| dist | 0.894 / 0.875 / 0.865 | 0.659 / 0.602 / 0.579 | 0.679 / 0.635 / 0.616 |
| compact | 1.000 / 0.998 / 0.999 | 1.000 / 0.990 / 0.962 | 1.000 / 1.000 / 1.000 |
| hyp32 | 0.999 / 0.872 / 0.503 | 0.999 / 0.635 / 0.349 | 1.000 / 0.881 / 0.524 |
| hyp64 | 1.000 / 0.866 / 0.496 | 1.000 / 0.623 / 0.312 | 0.998 / 0.875 / 0.526 |
| hypnorm | 1.000 / 1.000 / 0.995 | 0.999 / 0.799 / 0.553 | 1.000 / 0.997 / 0.989 |

## What the numbers say

**Every structured arm learns the training depth; they differ only in extrapolation.** At depth 4, compact, hyp32,
hyp64 and hypnorm are all at 0.998-1.000 on every task. The question is entirely what happens on trees twice as deep.

**Compact encodings extrapolate.** Learned SO(16) path products keep parent and sibling at 0.999-1.000 on 511-node
trees, and grandparent at 0.962. This is the existing approach in the literature (algebraic positional encodings), and
it is strong on these tasks.

**Hyperbolic encodings break, and the cause is not precision.** hyp32 and hyp64 fall to about 0.5 at depth 8 on every
task, and computing each relative transform exactly in float64 is no better (T3). The pilot's explanation stands: the
Stern-Brocot products have an expanding direction, so node pairs further apart than any in training produce scores the
model never saw.

**Normalising the hyperbolic transform fixes the one-step relations but not the two-step one.**
- parent: 0.995, and sibling: 0.989, within a point of compact.
- grandparent: 0.553, better than unnormalised hyp64 (0.312) but far below compact (0.962). It already slips at
  depth 6 (0.799 against compact's 0.990).
- A likely reason, not tested here: after dividing out the norm, a long hyperbolic product is close to rank one,
  pointing along its dominant eigenvector, so the relative transforms of all distant pairs look alike, and a two-step
  relation has to be picked out from many such pairs. Bounding the scale removes the large scores but not this loss of
  resolution.

**Distance alone is not enough, and sequence order is worse.** dist (tree distance, no direction) holds steady across
depths but plateaus at 0.58-0.87: it cannot tell a parent from a child or a sibling from a nephew. seq (RoPE on the
preorder index) fails at every depth, since preorder distance does not track tree relations.

## What carries forward

1. **Boundedness, not geometric fit, decides depth extrapolation** for tree positional encodings in attention. The
   motivating idea, that hyperbolic space matches a tree's exponential growth and should therefore encode it better,
   does not transfer to attention scores.
2. **Compact (rotation) path encodings are the right default** for tree-structured inputs. A normalised hyperbolic
   encoding matches them on one-step relations and loses on a two-step one, so the hyperbolic structure buys nothing
   on these tasks.
3. **The Stern-Brocot structure stops here as a positional encoding.** Reviving it would need a task that compact
   encodings fail; none of these three is one.
