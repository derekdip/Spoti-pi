"""POST-HOC for E1a: the symmetric-commutator argument needs P = I - eta H positive definite (eta < 1/lambda_max), so that the
normalised traces exceed 2. Split the pre-registered draws by that condition."""
import numpy as np, math
from e1_quadratic import allorders, spd
rng = np.random.default_rng(3)
for lab, lo, hi in (("PD steps (eta*lmax < 1)", .05, .99), ("indefinite steps (1 < eta*lmax < 1.9)", 1.01, 1.9)):
    ok = tot = 0
    for _ in range(200):
        HA, HB = spd(), spd(); eta = rng.uniform(lo, hi) / max(np.linalg.eigvalsh(HA).max(), np.linalg.eigvalsh(HB).max())
        for a, b, rc, rmin, rmax in allorders(np.eye(2) - eta * HA, np.eye(2) - eta * HB):
            tot += 1; ok += rc <= rmin * (1 + 1e-9)
    print(f"{lab}: interleaved fastest in {ok}/{tot} = {ok / tot:.4%}")
