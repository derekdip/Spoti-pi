import json, sys
from math import comb
d = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
r = {}
for res in (1, 5):
    obs = exp = lobs = lexp = ub = lb = ue = le = 0
    for p, v in d.items():
        if p % 8 != res: continue
        up = [k for k in range(4, p - 2, 4) if k > (p + 3) // 2]; lo = [k for k in range(4, p - 2, 4) if k <= (p + 3) // 2]
        S = set(v); u = [k for k in v if k > (p + 3) // 2]; l = [k for k in v if k <= (p + 3) // 2]
        ub += len(u); lb += len(l); ue += len(up) / p; le += len(lo) / p
        if res == 5:
            exp += comb(len(u), 2) / (len(up) - 1); lexp += comb(len(l), 2) / (len(lo) - 1)
            obs += sum(1 for k in u if (3 * p + 1) // 2 - k in S and (3 * p + 1) // 2 - k > k)
            lobs += sum(1 for k in l if (p + 3) // 2 - k in S and (p + 3) // 2 - k > k)
    r[res] = dict(upper_bad=ub, upper_exp=round(ue, 1), lower_bad=lb, lower_exp=round(le, 1),
                  mirror_up=obs, mirror_up_exp=round(exp, 2), mirror_lo=lobs)
print(r)
a, b = r[5], r[1]
print("R1", a["mirror_up"] >= max(4, 5 * a["mirror_up_exp"]), "| R2", a["mirror_lo"] <= 1,
      "| R3", a["upper_bad"] >= 1.5 * a["upper_exp"] and 0.6 <= a["lower_bad"] / a["lower_exp"] <= 1.5 and 0.6 <= b["upper_bad"] / b["upper_exp"] <= 1.5,
      "| R4", 2 * a["mirror_up"] >= a["upper_bad"] / 3)
