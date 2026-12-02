# TREE-1 report (frozen scorer output)

runs loaded: 63 (expected 63)

## accuracy (mean over seeds) at test depth 4 / 6 / 8 (trained on depth <= 4)

| arm | parent | grandparent | sibling | mean at depth 8 |
|---|---|---|---|---|
| none | 0.210 / 0.162 / 0.128 | 0.064 / 0.105 / 0.100 | 0.199 / 0.148 / 0.125 | 0.117 |
| seq | 0.547 / 0.516 / 0.430 | 0.400 / 0.296 / 0.257 | 0.378 / 0.295 / 0.221 | 0.303 |
| dist | 0.894 / 0.875 / 0.865 | 0.659 / 0.602 / 0.579 | 0.679 / 0.635 / 0.616 | 0.687 |
| compact | 1.000 / 0.998 / 0.999 | 1.000 / 0.990 / 0.962 | 1.000 / 1.000 / 1.000 | 0.987 |
| hyp32 | 0.999 / 0.872 / 0.503 | 0.999 / 0.635 / 0.349 | 1.000 / 0.881 / 0.524 | 0.459 |
| hyp64 | 1.000 / 0.866 / 0.496 | 1.000 / 0.623 / 0.312 | 0.998 / 0.875 / 0.526 | 0.445 |
| hypnorm | 1.000 / 1.000 / 0.995 | 0.999 / 0.799 / 0.553 | 1.000 / 0.997 / 0.989 | 0.845 |

runs with non-finite logits at any test depth: 0 []

## bars

T1 compact mean depth-8 accuracy >= 0.95: 0.987: PASS
T2 hyp64 at least 0.10 below compact at depth 8: 0.445 vs 0.987: PASS
T3 hyp64 - hyp32 <= 0.05 at depth 8 (numerics are not the cause): -0.014: PASS
T4 hypnorm within 0.02 of compact at depth 8 (normalisation rescues): 0.845 vs 0.987: FAIL
T5 dist and seq below compact at depth 8: 0.687, 0.303 vs 0.987: PASS

## verdict

T1 PASS; T2 PASS; T3 PASS; T4 FAIL; T5 PASS;
