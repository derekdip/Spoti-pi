"""TWC-13 screen (see docs/twc13-prereg.md)."""
import json, glob, itertools, time
import numpy as np
from fractions import Fraction
from collections import defaultdict
from twc13_hilbert import features, MULT, FORMS, COEF
R = {}
for f in glob.glob("twc11_zeros_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
PR = sorted(p for p in R if p < 60000); col = {p: i for i, p in enumerate(PR)}
t0 = time.time(); FE = []; NAMES = []
for mk in MULT:
    FE.append(features(PR, mk)); NAMES += [(mk, k) for k in range(len(FORMS))]
    print("slot", mk, "done", round(time.time() - t0), "s", flush=True)
FE = np.vstack(FE); print("features", FE.shape, flush=True)
np.save("twc13_features.npy", FE)
KAPPA = {Fraction(n, d) for n in (1, 2, 3, 4, 6, 8) for d in (1, 2, 3, 4, 6, 8)}
def nm(i): mk, k = NAMES[i]; return f"m={mk} Q={[COEF[c] for c in FORMS[k]]}"
summary = {}
for F, orb in (("sl", (7, 11)), ("1/sl", (7, 11)), ("cl", (7, 11)), ("cl", (9,)), ("cl", (6,)), ("cl", (2, 10)), ("cl", (4, 8))):
    P = [p for p in PR if orb[0] in R[p][F][1]]; Y = np.array([orb[0] in R[p][F][0] for p in P])
    M = FE[:, [col[p] for p in P]]; tr = np.array(P) < 30000
    Z, NZ, TE = np.where(tr & Y)[0], np.where(tr & ~Y)[0], ~tr
    cands = []
    # (a) single vanishing
    for i in np.where((M[:, Z] == 0).all(1) & (M[:, NZ] != 0).all(1))[0]:
        pred = M[i] == 0; cands.append(("zero", nm(i), int((pred != Y)[TE].sum())))
    # (b) ratio rules via signature hashing on training zeros
    groups = defaultdict(list)
    for i in range(M.shape[0]):
        v = M[i, Z]
        if not v.any(): continue
        g = np.gcd.reduce(v); groups[(v // g).tobytes()].append((i, int(g)))
    for fl in groups.values():
        for (a, ga), (b, gb) in itertools.permutations(fl, 2):
            k = Fraction(ga, gb)
            if k not in KAPPA or (k == 1 and a > b): continue
            eq = M[a] * k.denominator == M[b] * k.numerator
            if eq[NZ].any(): continue
            cands.append((f"r1={k}*r2", nm(a) + " | " + nm(b), int((eq != Y)[TE].sum())))
    ntz = int(Y[TE].sum()); best = sorted(cands, key=lambda c: c[2])[:5]
    succ = [c for c in cands if c[2] <= 1 and ntz >= 5]
    summary[f"{F}{orb}"] = dict(primes=len(P), train_zeros=len(Z), test_zeros=ntz, test_primes=int(TE.sum()),
                                train_exact=len(cands), success=len(succ), best=best)
    print(F, orb, "primes", len(P), "train zeros", len(Z), "test zeros", ntz,
          "| train-exact", len(cands), "| success", len(succ), flush=True)
    for c in best: print("   ", c[0], "test errors", c[2], "::", c[1][:160])
json.dump(summary, open("twc13_summary.json", "w"), indent=1, default=str)
