"""KAN-1 tasks: four synthetic, eight Feynman equations, six real datasets. Inputs mapped to [0, 1] by a known
domain (synthetic, Feynman) or by the training split's min and max (real; test clipped). Targets z-scored on the
training split, so every RMSE is in units of the target's standard deviation."""
import math, sys
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
N_TR, N_TE, REAL_CAP_TR, REAL_CAP_TE = 2000, 2000, 4000, 3000

def _relu(z): return np.maximum(z, 0)
SYNTH = {
    "S1_rational_kinks": (lambda X: np.abs(X[:, 0] - 1/3) + 2 * _relu(X[:, 1] - 2/5) + np.sin(2*np.pi*X[:, 2]) * X[:, 3], "uniform"),
    "S2_irrational_kinks": (lambda X: np.abs(X[:, 0] - 1/np.pi) + 2 * _relu(X[:, 1] - (np.sqrt(2) - 1)) + np.sin(2*np.pi*X[:, 2]) * X[:, 3], "uniform"),
    "S3_smooth": (lambda X: np.exp(np.sin(np.pi*X[:, 0]) + X[:, 1]**2) + X[:, 2] * X[:, 3], "uniform"),
    "S4_concentrated": (lambda X: np.tanh(30*(X[:, 0] - 0.5)) + X[:, 1]**2 + np.sin(4*np.pi*X[:, 2]) + X[:, 3], "beta"),
}
# AI Feynman equations with their sampling ranges
FEYN = {
    "F_I.6.2": (lambda v: np.exp(-(v[1]/v[0])**2/2)/(np.sqrt(2*np.pi)*v[0]), [(1, 3), (1, 3)]),
    "F_I.12.2": (lambda v: v[0]*v[1]/(4*np.pi*v[2]*v[3]**2), [(1, 5)]*4),
    "F_I.15.3x": (lambda v: (v[0] - v[1]*v[3])/np.sqrt(1 - v[1]**2/v[2]**2), [(5, 10), (1, 2), (3, 20), (1, 2)]),
    "F_I.18.4": (lambda v: (v[0]*v[2] + v[1]*v[3])/(v[0] + v[1]), [(1, 5)]*4),
    "F_I.27.6": (lambda v: 1/(1/v[0] + v[1]/v[2]), [(1, 5)]*3),
    "F_I.34.8": (lambda v: v[0]*v[1]*v[2]/v[3], [(1, 5)]*4),
    "F_I.37.4": (lambda v: v[0] + v[1] + 2*np.sqrt(v[0]*v[1])*np.cos(v[2]), [(1, 5)]*3),
    "F_I.40.1": (lambda v: v[0]*np.exp(-v[1]*v[2]*v[3]/(v[4]*v[5])), [(1, 5)]*6),
}
REAL = ("diabetes", "mpg", "concrete", "winered", "abalone", "california")
TASKS = list(SYNTH) + list(FEYN) + [f"R_{n}" for n in REAL]

def _pack(Xtr, ytr, Xte, yte, seed):
    m, s = ytr.mean(), ytr.std()
    t = lambda a: torch.tensor(a, dtype=torch.float32)
    return dict(Xtr=t(Xtr), ytr=t((ytr - m)/s), Xte=t(Xte), yte=t((yte - m)/s), seed=seed)

def make(name, seed):
    rng = np.random.default_rng(10007 * seed + sum(map(ord, name)))
    if name in SYNTH:
        f, dist = SYNTH[name]
        draw = (lambda n: rng.uniform(0, 1, (n, 4))) if dist == "uniform" else (lambda n: rng.beta(8, 8, (n, 4)))
        Xtr, Xte = draw(N_TR), draw(N_TE)
        return _pack(Xtr, f(Xtr), Xte, f(Xte), seed)
    if name in FEYN:
        f, rngs = FEYN[name]; lo = np.array([a for a, _ in rngs]); hi = np.array([b for _, b in rngs])
        V = lambda n: lo + (hi - lo) * rng.uniform(0, 1, (n, len(rngs)))
        Vtr, Vte = V(N_TR), V(N_TE)
        return _pack((Vtr - lo)/(hi - lo), f(Vtr.T), (Vte - lo)/(hi - lo), f(Vte.T), seed)
    from rgre_ml.real import split
    Xtr, ytr, Xte, yte, _ = split(name[2:], seed)
    if len(Xtr) > REAL_CAP_TR:
        i = rng.permutation(len(Xtr))[:REAL_CAP_TR]; Xtr, ytr = Xtr[i], ytr[i]
    if len(Xte) > REAL_CAP_TE:
        i = rng.permutation(len(Xte))[:REAL_CAP_TE]; Xte, yte = Xte[i], yte[i]
    lo, hi = Xtr.min(0), Xtr.max(0); span = np.where(hi > lo, hi - lo, 1.0)
    return _pack((Xtr - lo)/span, ytr, np.clip((Xte - lo)/span, 0, 1), yte, seed)
