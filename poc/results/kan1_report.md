# KAN-1 report (frozen scorer output)

runs loaded: 324; tasks 18; arms ['dyadic', 'farey', 'full', 'mixed', 'quantile', 'uniform']; missing 0

## S = mean over seeds and budgets of ln(test RMSE) (lower is better)

| task | dyadic | farey | full | mixed | quantile | uniform |
|---|---|---|---|---|---|---|
| F_I.12.2 | -2.371 | -2.231 | -1.974 | -2.364 | **-2.578** | -1.286 |
| F_I.15.3x | -3.849 | -3.536 | -3.674 | -3.713 | **-4.452** | -4.342 |
| F_I.18.4 | -4.166 | -3.833 | -3.036 | -4.053 | **-5.109** | -5.010 |
| F_I.27.6 | -4.504 | -3.962 | -3.919 | -4.293 | **-5.053** | -5.006 |
| F_I.34.8 | -3.846 | -3.568 | -3.447 | -3.795 | **-4.257** | -3.626 |
| F_I.37.4 | -3.762 | -3.444 | -3.393 | -3.581 | -4.555 | **-4.772** |
| F_I.40.1 | -3.345 | -2.913 | -2.982 | -3.173 | **-3.911** | -3.505 |
| F_I.6.2 | -5.582 | -5.178 | -4.969 | -5.102 | **-6.143** | -5.975 |
| R_abalone | -0.337 | -0.336 | -0.365 | **-0.370** | -0.299 | 0.366 |
| R_california | -0.520 | -0.533 | -0.583 | **-0.603** | -0.475 | -0.203 |
| R_concrete | -0.970 | -0.897 | -0.982 | -0.992 | **-1.041** | -0.694 |
| R_diabetes | 0.045 | 0.069 | **-0.008** | 0.065 | 0.077 | 0.297 |
| R_mpg | **-0.873** | -0.782 | -0.857 | -0.838 | -0.751 | -0.392 |
| R_winered | -0.106 | -0.085 | -0.131 | **-0.132** | -0.011 | 0.510 |
| S1_rational_kinks | -3.446 | -3.028 | -2.733 | -3.349 | **-3.861** | -3.729 |
| S2_irrational_kinks | -3.471 | -2.904 | -2.630 | -3.286 | **-3.848** | -3.630 |
| S3_smooth | -3.556 | -3.174 | -2.890 | -3.523 | **-4.736** | -4.345 |
| S4_concentrated | -3.078 | -3.053 | -2.971 | -2.953 | **-3.666** | -2.338 |

## B1 robustness

- dyadic: collapse events 1 of 432 refinement stages (0.2%); runs ending above 2x their own best 0 of 54
- farey: collapse events 1 of 432 refinement stages (0.2%); runs ending above 2x their own best 0 of 54
- full: collapse events 10 of 432 refinement stages (2.3%); runs ending above 2x their own best 1 of 54
- mixed: collapse events 8 of 432 refinement stages (1.9%); runs ending above 2x their own best 0 of 54
- quantile: collapse events 3 of 378 refinement stages (0.8%); runs ending above 2x their own best 2 of 54
- uniform: collapse events 6 of 378 refinement stages (1.6%); runs ending above 2x their own best 27 of 54
B1: hat arms 20/1728 events (bar <= 2% and fewer than the spline arms' 9): FAIL

## B2-B5

B2: dyadic vs uniform: wins 9, ties 0, losses 9 -> wins 9 (bar >= 10): FAIL
B3a: farey beats dyadic on S1_rational_kinks (S diff +0.418, bar < -0.02): FAIL
B3b: dyadic beats farey on 16 of 18 tasks (bar >= 12): PASS
B4a: mixed vs dyadic: wins 4, ties 1, losses 13 -> wins+ties 5 (bar >= 12): FAIL
B4b: mixed vs farey: wins 15, ties 1, losses 2 -> wins 15 (bar >= 12): PASS
B5: full vs mixed: wins 1, ties 6, losses 11 -> wins 1 (bar >= 10): FAIL

## by family: wins-ties-losses

- dyadic vs uniform: synthetic 1-0-3; feynman 2-0-6; real 6-0-0
- dyadic vs quantile: synthetic 0-0-4; feynman 0-0-8; real 5-0-1
- mixed vs dyadic: synthetic 0-0-4; feynman 0-1-7; real 4-0-2
- mixed vs farey: synthetic 3-0-1; feynman 7-0-1; real 5-1-0
- full vs mixed: synthetic 0-1-3; feynman 0-0-8; real 1-5-0
- farey vs dyadic: synthetic 0-0-4; feynman 0-0-8; real 0-2-4

## B6 stopping (dyadic, farey, mixed runs)

- null: mean regret 0.0241, median 0.0023, zero-regret share 0.21 (n=162)
- one_percent: mean regret 0.0602, median 0.0006, zero-regret share 0.35 (n=162)
- never: mean regret 0.0625, median 0.0005, zero-regret share 0.36 (n=162)
B6: null stop's mean regret below never-stop and one-percent: PASS

## reference: best test RMSE over budgets, median over runs by family

- dyadic: synthetic 0.0113; feynman 0.0099; real 0.5801
- farey: synthetic 0.0207; feynman 0.0188; real 0.5866
- full: synthetic 0.0240; feynman 0.0194; real 0.5814
- mixed: synthetic 0.0120; feynman 0.0116; real 0.5768
- quantile: synthetic 0.0033; feynman 0.0033; real 0.5823
- uniform: synthetic 0.0040; feynman 0.0030; real 0.5801

## verdict

B1 FAIL; B2 FAIL; B3a FAIL; B3b PASS; B4a FAIL; B4b PASS; B5 FAIL; B6 PASS;
