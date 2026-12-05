"""LIN-1 post-hoc (not preregistered): fit size and divisibility as alpha n log n + beta n + c log n + d,
since ratios to n log n converge too slowly for the frozen A1/T2 thresholds."""
import json, math
import numpy as np, mpmath as mp
from lemniscate import lemniscate
from lin1 import inert_div, model

def fit(ns, ys):
    ns = np.array(ns, float); X = np.stack([ns * np.log(ns), ns, np.log(ns), np.ones_like(ns)], 1)
    return np.linalg.lstsq(X, np.array(ys), rcond=None)[0]

A = lemniscate(801)
ns = list(range(101, 802, 20))
a_size = fit(ns, [math.log(A[n] ** 2) for n in ns])
a_div = fit(ns, [inert_div(A[n], n) for n in ns])
a_mod = fit(ns, [model(n) for n in ns])
R = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi)) / mp.sqrt(2)
LpL4 = 0.2456095847773142; g = float(mp.euler)
print(f"A_n size:  alpha {a_size[0]:.3f} (expect 2), beta {a_size[1]:.3f} (expect -2(1+log R) = {float(-2*(1+mp.log(R))):.3f})")
print(f"A_n div:   alpha {a_div[0]:.3f} (expect 1), beta {a_div[1]:.3f}")
print(f"full model: alpha {a_mod[0]:.3f}, beta {a_mod[1]:.3f} (asymptotic -gamma + L'/L(1,chi_-4) - log 2 = {-g + LpL4 - math.log(2):.3f})")
T = json.load(open("lin1.json"))["T"]
tn = [t["n"] for t in T if t["n"] >= 120]; tsz = [t["size_ratio"] * t["n"] * math.log(t["n"]) for t in T if t["n"] >= 120]
X = np.stack([np.array(tn) * np.log(tn), np.array(tn, float)], 1); ab = np.linalg.lstsq(X, np.array(tsz), rcond=None)[0]
print(f"theta N_k size (4 points, 2-param fit): alpha {ab[0]:.3f} (expect 1), beta {ab[1]:.3f}")
