"""TWC-15 evaluation (criteria fixed in docs/twc15-prereg.md)."""
import json, glob, sys
import numpy as np, sympy as sp
from scipy.stats import poisson
from twc15_fitclass import CLASSES, load, trials
pr = json.load(open("twc15_predictions.json"))
T = load([f for f in glob.glob("twc11_zeros_*.json") if int(f.split("_")[2]) >= 200000])
print("test primes loaded", len(T), "expected", pr["n_test_primes"])
m1 = 0; llm = llf = 0.0
for key, d in pr["classes"].items():
    F = key[:key.index("(")]; cls = tuple(int(x) for x in key[key.index("(") + 1:-1].replace(" ", "").strip(",").split(","))
    P, Y = trials(T, F, cls); obs = int(Y.sum())
    th, ga = d["theta"], d["gamma"]
    qm = np.exp(d["logA"]) * (P / 1e4) ** (-th) * (np.log(P) / np.log(1e4)) ** ga
    qf = np.exp(d["free_logA"]) * (P / 1e4) ** (-d["free_theta"])
    Em, Ef = qm.sum(), qf.sum(); lo, hi = d["interval95"]; ok = lo <= obs <= hi; m1 += ok
    lm, lf = poisson.logpmf(obs, Em), poisson.logpmf(obs, Ef); llm += lm; llf += lf
    print(f"{key:12s} trials {len(P):5d} observed {obs:4d} | model E {Em:6.1f} [{lo:.0f},{hi:.0f}] {'IN ' if ok else 'OUT'} | free E {Ef:6.1f} | logL model {lm:6.2f} free {lf:6.2f}")
print(f"M1: {m1}/8 inside (need >= 7) -> {'PASS' if m1 >= 7 else 'FAIL'}")
print(f"M2: summed logL model {llm:.2f} vs free {llf:.2f} -> {'PASS' if llm >= llf else 'FAIL'}")
