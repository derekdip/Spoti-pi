"""Per-class zero-rate fits vs discretization model. P(zero) = A p^-theta (log p)^gamma."""
import json, glob, sys
import numpy as np
from scipy.optimize import minimize
CLASSES = {(7, 11): ("pair", .75), (2, 10): ("pair", .5), (4, 8): ("pair", .5), (1, 5): ("pair", .25),
           (9,): ("self", .75), (6,): ("self", .5), (3,): ("self", .25)}
def pred(kind, s): return (1 - s, 1.5) if kind == "pair" else ((1 - s) / 2, 0.25)
def load(files):
    R = {}
    for f in files: R.update({int(k): v for k, v in json.load(open(f)).items()})
    return R
def trials(R, F, cls):
    P, Y = [], []
    for p, d in sorted(R.items()):
        z, el = d[F]
        if cls[0] in el: P.append(p); Y.append(cls[0] in z)
    return np.array(P, float), np.array(Y, float)
def nll(A, P, Y, th, ga):
    q = np.clip(np.exp(A) * (P / 1e4) ** (-th) * (np.log(P) / np.log(1e4)) ** ga, 1e-12, 1 - 1e-9)
    return -np.sum(Y * np.log(q) + (1 - Y) * np.log(1 - q))
def fit_free(P, Y):
    r = minimize(lambda v: nll(v[0], P, Y, v[1], 0.0), [np.log(max(Y.mean(), 1e-3)), .2], method="Nelder-Mead"); return r.x, r.fun
def fit_fixed(P, Y, th, ga):
    r = minimize(lambda v: nll(v[0], P, Y, th, ga), [np.log(max(Y.mean(), 1e-3))], method="Nelder-Mead"); return r.x[0], r.fun
if __name__ == "__main__":
    R = load(glob.glob("twc11_zeros_*.json"))
    for F in ("sl", "1/sl", "cl"):
        for cls, (kind, s) in CLASSES.items():
            P, Y = trials(R, F, cls)
            if len(P) == 0 or Y.sum() < 3: 
                if len(P): print(f"{F:4s} {str(cls):8s} n={len(P)} zeros={int(Y.sum())} (too few)"); continue
                continue
            (A, thf), lf = fit_free(P, Y); th, ga = pred(kind, s)
            # effective exponent of p^-th (log p)^ga over the data range, for comparison with the free power-law fit
            thx = th - ga / np.mean(np.log(P))
            Ax, lx = fit_fixed(P, Y, th, ga)
            print(f"{F:4s} {str(cls):8s} n={len(P):5d} zeros={int(Y.sum()):4d} | free theta={thf:.2f} | model theta={th:.3f} gamma={ga} (effective {thx:.2f}) | dNLL(model-free)={lx - lf:.1f}")
