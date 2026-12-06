"""POST-HOC diagnostic (not preregistered): best single 'r_Q(m nu) = 0' predictor per target by MCC on all p < 60000."""
import json, glob, numpy as np
R = {}
for f in glob.glob("twc11_zeros_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
PR = sorted(p for p in R if p < 60000); col = {p: i for i, p in enumerate(PR)}
FE = np.load("twc13_features.npy")
for F, orb in (("sl", (7, 11)), ("1/sl", (7, 11)), ("cl", (7, 11)), ("cl", (9,)), ("cl", (6,)), ("cl", (2, 10)), ("cl", (4, 8))):
    P = [p for p in PR if orb[0] in R[p][F][1]]; Y = np.array([orb[0] in R[p][F][0] for p in P])
    Z = (FE[:, [col[p] for p in P]] == 0)
    tp = (Z & Y).sum(1); fp = (Z & ~Y).sum(1); fn = (~Z & Y).sum(1); tn = (~Z & ~Y).sum(1)
    mcc = (tp*tn - fp*fn) / np.sqrt(np.maximum((tp+fp)*(tp+fn)*(tn+fp)*(tn+fn), 1))
    i = int(np.argmax(mcc))
    print(f"{F}{orb}: zeros {Y.sum()}/{len(Y)}  best MCC {mcc[i]:.3f} (tp {tp[i]} fp {fp[i]} fn {fn[i]})")
