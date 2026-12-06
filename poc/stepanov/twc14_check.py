"""TWC-14 P1/P2 evaluation."""
import json, glob, math
from collections import defaultdict, Counter
import sympy as sp
R = {}
for f in glob.glob("twc14_c_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
print("primes", len(R), "max", max(R))
stats = defaultdict(lambda: Counter()); viol = defaultdict(list); vals = defaultdict(Counter)
for p, d in R.items():
    for key, c in d.items():
        cls = key[key.index("("):]; pair = "," in cls
        if c == 0: stats[key]["zero"] += 1; continue
        if not isinstance(c, int): stats[key]["unfit"] += 1; viol[key].append((p, "unfit", c)); continue
        stats[key]["n"] += 1; vals[key][c] += 1; f = sp.factorint(c)
        if pair:
            bad = {q: e for q, e in f.items() if q % 12 in (5, 7) and e % 2}
            stats[key]["informative"] += any(q % 12 in (5, 7) for q in f)
            if bad: viol[key].append((p, c))
        else:
            sq = all(e % 2 == 0 for e in f.values()); sq3 = all(e % 2 == 0 for q, e in f.items() if q != 3)
            stats[key]["informative"] += c > 1
            if not sq: stats[key]["not_square"] += 1
            if not sq3: viol[key].append((p, c))
            elif not sq: stats[key]["square_up_to_3"] += 1
for key in sorted(stats):
    s = stats[key]; print(f"{key:14s}", dict(s), "violations", len(viol[key]), viol[key][:6])
    print("      top c:", vals[key].most_common(14))
