# TREE-1: compact versus hyperbolic free-group positional encodings for trees. Preregistration (frozen before the scored seeds run)

## Question

Tree positional encodings that generalise RoPE map the path to a node, a word in the left- and right-child generators,
to a matrix. The attention score then depends on the relative path through A_a^-1 A_b. All published versions found
use compact, orthogonal matrices: Kogkalidis et al., Algebraic Positional Encodings (arXiv 2312.16045), and the group
framework of GRAPE (arXiv 2512.07805). This experiment asks whether the hyperbolic alternative matches the tree's
exponential growth better: the Stern-Brocot generators L = [[1,0],[t,1]], R = [[1,t],[0,1]], with learned t spread
over scales like RoPE's frequencies.

## Design

- **Code:** `poc/treepe/treepe.py`, `run.py`, `score.py` (frozen with this document), `test_treepe.py`.
- **Tests:** trees and labels; exact tree distances; the relative transform from a parent to its child equals the
  generator; all arms run. All pass.
- **Model:** 2-layer transformer, width 64, 4 heads of dimension 16, bidirectional.
- **Training:** AdamW, 3000 steps of 32 trees, one-cycle schedule with peak lr 3e-3.
- **Data:** random full binary trees with expansion probability 0.6 and a random token per node (16 symbols), in
  preorder.
- **Tasks:** output the token of the node's parent, grandparent or sibling. Accuracy is over nodes that have one.
- **Depths:** train on depth up to 4; test on 64 trees of depth exactly 4, 6 and 8 (up to 511 nodes).
- **Arms (7):**
  - `none`;
  - `seq`: RoPE on the preorder index;
  - `dist`: a learned additive bias times tree distance, with no direction;
  - `compact`: learned SO(16) generators per head, factorised;
  - `hyp32`: Stern-Brocot blocks, factorised in float32;
  - `hyp64`: the same, with A_a^-1 A_b formed per pair in float64;
  - `hypnorm`: hyp64 with each relative 2x2 block divided by its Frobenius norm / sqrt 2. Bounded scores, with the
    direction kept.
- **Seeds:** 1, 2, 3 are scored; seed 0 is the pilot.

## The declared pilot (seed 0, parent task; excluded from every bar)

Accuracy at depth 4 / 6 / 8:

| arm | depth 4 | depth 6 | depth 8 |
|---|---|---|---|
| compact | 1.000 | 0.998 | 1.000 |
| hyp32 | 1.000 | 0.872 | 0.450 |
| hyp64 | 0.999 | 0.891 | 0.497 |
| dist | 0.906 | 0.878 | 0.872 |
| seq | 0.556 | 0.503 | 0.404 |
| none | 0.233 | 0.168 | 0.127 |

**This refuted the hypothesis that motivated the experiment:**
- The hypothesis was that compact encodings dilute attention as trees grow and hyperbolic ones do not.
- In fact compact encodings extrapolate perfectly to 511-node trees, and the hyperbolic ones break down.
- Float64 does not rescue them, so the cause is not numerical.
- The proposed mechanism: hyperbolic relative transforms have an expanding direction. For node pairs further apart
  than any seen in training (distance up to 16, against 8 in training) they produce unseen, unbounded scores of either
  sign that capture attention.

So the `hypnorm` arm was added, and the bars below were written after the pilot, which they disclose.

## Bars (frozen; mean accuracy over the 3 tasks and 3 seeds at depth 8)

| bar | statement | prediction |
|---|---|---|
| T1 | compact >= 0.95 | pass |
| T2 | hyp64 at least 0.10 below compact | pass |
| T3 | hyp64 - hyp32 <= 0.05 (numerics are not the cause) | pass |
| T4 | hypnorm within 0.02 of compact (normalisation rescues the hyperbolic encoding) | uncertain |
| T5 | dist and seq below compact | pass |

## What each outcome would mean

- **T1-T3 hold:** boundedness, not geometry, decides depth extrapolation of tree positional encodings. The matching of
  exponential growth by hyperbolic space does not carry over to attention scores.
- **T4 holds:** a normalised hyperbolic encoding is as good as a compact one, so the hyperbolic structure costs nothing
  once bounded. Whether it then buys anything would need tasks that compact encodings fail.
- **T4 fails:** compact encodings are simply the right choice here.
