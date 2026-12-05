"""Zero rate vs p by series and s-class; ML fit rate = A p^-theta (positions are pairs -> count one per conjugate pair)."""
import json, glob
import numpy as np
from scipy.optimize import minimize
conj = {j: next(k for k in range(12) if k % 4 == j % 4 and (k + j) % 3 == 0) for j in range(12)}
R = {}
for f in glob.glob("twc11_zeros_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
print("primes", len(R), "max", max(R))
rng = np.random.default_rng(0)
for F in ("sl", "1/sl", "cl"):
    for s in (0.75, 0.5, 0.25):
        P, Y = [], []
        for p, d in R.items():
            z, el = d[F]
            seen = set()
            for j in el:
                if (j + conj[j]) / 24 != s or j in seen: continue
                seen |= {j, conj[j]}; P.append(p); Y.append(j in z)     # one trial per orbit (pairs vanish together)
        if not P: continue
        P, Y = np.array(P, float), np.array(Y, float)
        bins = [13, 3000, 10000, 30000, 70000, 130000, 200001]
        row = " ".join(f"{lo//1000}-{hi//1000}k:{Y[(P>=lo)&(P<hi)].mean():.3f}" for lo, hi in zip(bins, bins[1:]) if ((P>=lo)&(P<hi)).any())
        def nll(th, P=P, Y=Y):
            q = np.clip(np.exp(th[0]) * (P / 1e4) ** (-th[1]), 1e-9, 1 - 1e-9)
            return -np.sum(Y * np.log(q) + (1 - Y) * np.log(1 - q))
        fit = minimize(nll, [np.log(max(Y.mean(), 1e-3)), 0.2], method="Nelder-Mead").x
        bs = []
        for _ in range(200):
            idx = rng.integers(0, len(P), len(P)); bs.append(minimize(nll, fit, args=(P[idx], Y[idx]), method="Nelder-Mead").x[1])
        print(f"{F:5s} s={s}: n={len(P)} zeros={int(Y.sum())} | {row} | theta={fit[1]:.2f} ± {np.std(bs):.2f}")
