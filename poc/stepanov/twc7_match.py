import sys, json
from collections import defaultdict
import cypari2
from twc7_lfun3 import CH, run, pari
conds = {1: 256, 2: 64, 3: 256, 4: 128, 5: 256, 6: 128, 7: 256}
rows = json.load(open('twc7_order12.json'))['rows']
Z = defaultdict(dict)
for p, F, z in rows: Z[p][F] = sorted(z)
out = {}
for p in [int(x) for x in sys.argv[1].split(",")]:
    NM = max(4000, 50 * p)
    res = {}
    for ci, c2 in conds.items():
        zs = []
        for j in range(1, 12):
            L = run(p, NM, CH[ci], j, c2 * p)
            try:
                pari.lfunrootres(L)
                if abs(complex(pari.lfun(L, 1))) < 1e-8: zs.append(j)
            except cypari2.PariError: zs.append(f"e{j}")
        res[ci] = zs
    out[p] = res
    print(p, p % 16, "sl:", Z[p].get('sl'), "1/sl:", Z[p].get('1/sl'), "| L-zeros by eta:", res, flush=True)
json.dump(out, open("twc7_match_%s.json" % sys.argv[1].replace(",", "_")[:40], "w"))
