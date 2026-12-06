"""Freeze TWC-15 predictions: expected zero counts on fresh primes 200k < p < 500k (eligibility depends only on p)."""
import json, glob
import numpy as np, sympy as sp
from scipy.stats import poisson
from twc8_hecke import elig
from twc15_fitclass import CLASSES, pred, load, trials, fit_free, fit_fixed
R = load(glob.glob("twc11_zeros_*.json"))
test = [int(p) for p in sp.primerange(200000, 500000) if p % 12 == 1]
out = {"n_test_primes": len(test), "classes": {}}
for F in ("sl", "1/sl", "cl"):
    for cls, (kind, s) in CLASSES.items():
        P, Y = trials(R, F, cls)
        if Y.sum() < 10: continue
        th, ga = pred(kind, s); A, _ = fit_fixed(P, Y, th, ga); (Af, thf), _ = fit_free(P, Y)
        Pt = np.array([p for p in test if elig(F, p, cls[0])], float)
        qm = np.exp(A) * (Pt / 1e4) ** (-th) * (np.log(Pt) / np.log(1e4)) ** ga
        qf = np.exp(Af) * (Pt / 1e4) ** (-thf)
        Em, Ef = qm.sum(), qf.sum(); lo, hi = poisson.ppf(0.025, Em), poisson.ppf(0.975, Em)
        key = f"{F}{cls}"
        out["classes"][key] = dict(kind=kind, s=s, theta=th, gamma=ga, logA=A, free_theta=thf, free_logA=Af,
                                   n_test=len(Pt), expected_model=Em, interval95=[lo, hi], expected_free=Ef)
        print(f"{key:12s} test trials {len(Pt):5d} | model E={Em:6.1f} 95% [{lo:.0f}, {hi:.0f}] | free-theta E={Ef:6.1f}")
json.dump(out, open("twc15_predictions.json", "w"), indent=1)
