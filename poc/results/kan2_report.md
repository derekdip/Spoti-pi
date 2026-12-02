# KAN-2 report (frozen scorer output)

runs loaded: 216; tasks 18; arms ['cubic', 'dyadic', 'quantile', 'uniform']; missing 0

## S = mean over seeds and budgets of ln(test RMSE) (lower is better)

| task | cubic | dyadic | quantile | uniform |
|---|---|---|---|---|
| F_I.12.2 | **-4.346** | -3.824 | -3.497 | -3.147 |
| F_I.15.3x | **-4.554** | -4.008 | -4.313 | -3.671 |
| F_I.18.4 | -4.605 | -3.700 | **-4.662** | -3.870 |
| F_I.27.6 | **-4.900** | -4.451 | -4.855 | -4.754 |
| F_I.34.8 | **-5.700** | -4.514 | -4.719 | -4.277 |
| F_I.37.4 | -4.452 | -3.826 | **-4.959** | -4.659 |
| F_I.40.1 | -3.895 | -3.697 | **-4.248** | -2.771 |
| F_I.6.2 | -5.906 | -5.912 | -6.054 | **-6.564** |
| R_abalone | **-0.409** | -0.371 | -0.322 | 0.025 |
| R_california | **-0.594** | -0.525 | -0.462 | -0.356 |
| R_concrete | **-1.085** | -1.014 | -1.021 | -0.986 |
| R_diabetes | 0.069 | 0.023 | **0.021** | 0.036 |
| R_mpg | -0.763 | **-0.778** | -0.747 | -0.303 |
| R_winered | **-0.097** | -0.057 | 0.043 | 0.170 |
| S1_rational_kinks | -3.572 | -3.350 | -3.709 | **-3.733** |
| S2_irrational_kinks | -3.724 | -3.515 | **-3.883** | -3.631 |
| S3_smooth | -4.229 | -3.723 | **-4.744** | -4.664 |
| S4_concentrated | -3.479 | **-3.533** | -3.355 | -2.977 |

## bars

C1: cubic vs quantile on the 12 smooth tasks: 5-0-7; wins+ties 5 (bar >= 8): FAIL
C2: real data: cubic vs uniform 5-0-1 (bar wins >= 5); cubic vs dyadic 4-1-1 (bar wins+ties >= 4): PASS
C3: cubic runs ending above 2x their own best: 0 of 54 (bar <= 2): PASS
    (all arms: cubic 0/54, collapse events 0, dyadic 0/54, collapse events 4, quantile 0/54, collapse events 3, uniform 32/54, collapse events 6)
C4: cubic within 0.02 of the best arm on 9 of 18 tasks (bar >= 12): FAIL
    null: mean regret 0.0077, median 0.0014, zero-regret share 0.26 (n=54)
    one_percent: mean regret 0.0800, median 0.0002, zero-regret share 0.43 (n=54)
    never: mean regret 0.0800, median 0.0002, zero-regret share 0.43 (n=54)
C5: null stop's mean regret on cubic runs below never-stop and one-percent: PASS

## by family: wins-ties-losses

- cubic vs quantile: synthetic 1-0-3; feynman 4-0-4; real 4-1-1
- cubic vs uniform: synthetic 2-0-2; feynman 6-0-2; real 5-0-1
- cubic vs dyadic: synthetic 3-0-1; feynman 7-1-0; real 4-1-1
- dyadic vs uniform: synthetic 1-0-3; feynman 4-0-4; real 5-1-0
- dyadic vs quantile: synthetic 1-0-3; feynman 1-0-7; real 4-2-0

## reference: best test RMSE over budgets, median over runs by family

- cubic: synthetic 0.0054; feynman 0.0038; real 0.5682
- dyadic: synthetic 0.0107; feynman 0.0085; real 0.5760
- quantile: synthetic 0.0033; feynman 0.0034; real 0.5705
- uniform: synthetic 0.0041; feynman 0.0035; real 0.5718

## verdict

C1 FAIL; C2 PASS; C3 PASS; C4 FAIL; C5 PASS;
