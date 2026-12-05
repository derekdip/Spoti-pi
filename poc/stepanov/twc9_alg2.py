import sys, itertools
from twc9_alg import Lvals, pari
p = int(sys.argv[1]); o, OM = Lvals(p)
z24 = [pari("exp(2*Pi*I*%d/24)" % e) for e in range(8)]
for j, d in o.items():
    if abs(d["L"]) < 1e-20: continue
    found = []
    for (pn, pf), (gn, gf), (rn, rf) in itertools.product(
            [("1", 1), ("sqrtp", pari.sqrt(p)), ("p", p)],
            [("1", 1), ("g", d["g"]), ("cg", pari.conj(d["g"]))],
            [("1", 1), ("pi", pari("Pi")), ("1/pi", 1 / pari("Pi"))]):
        v = d["L"] * pf * gf * rf / OM
        ld = [int(c) for c in pari.lindep([v] + z24)]
        if ld[0] and max(abs(c) for c in ld) < 10**5: found.append((pn, gn, rn, ld))
    print(p, j, "|L|=%.4f" % float(abs(d["L"])), found[:3], flush=True)
