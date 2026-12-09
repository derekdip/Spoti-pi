"""Is each local image W(D) a Lagrangian for the Hilbert symbol on Q2(i)*/squares (an alternating form since -1 is a square)?"""
import json, itertools
import cypari2; pari = cypari2.Pari()
from twc18_local2 import canon2, gm
nf = pari.nfinit("y^2+1"); pr = pari.idealprimedec(nf, 2)[0]
REP = {}
for a in range(-8, 9):
    for b in range(-8, 9):
        if (a, b) != (0, 0): REP.setdefault(canon2((a, b)), (a, b))
el = lambda g: pari(f"{g[0]}+{g[1]}*y")
H = {(c, d): int(pari.nfhilbert(nf, el(REP[c]), el(REP[d]), pr)) for c in REP for d in REP}
C = list(REP)
print("alternating ((x,x)=1 for all x):", all(H[(c, c)] == 1 for c in C))
print("nondegenerate (radical trivial):", [c for c in C if all(H[(c, d)] == 1 for d in C)])
T = json.load(open("twc18_local2_table.json"))
imgs = {frozenset((c[0], tuple(c[1])) for c in v) for v in T.values()}
iso = all(H[(c, d)] == 1 for S in imgs for c in S for d in S)
# enumerate all Lagrangians = isotropic subgroups of order 4
sq = canon2((1, 0)); mul = lambda c, d: canon2(gm(REP[c], REP[d]))
lag = set()
for c, d in itertools.combinations([x for x in C if x != sq], 2):
    S = frozenset({sq, c, d, mul(c, d)})
    if len(S) == 4 and all(H[(x, y)] == 1 for x in S for y in S): lag.add(S)
print("every image is isotropic:", iso, "| #Lagrangians:", len(lag), "| #distinct images:", len(imgs), "| images == all Lagrangians:", imgs == lag)
json.dump({f"{c[0]}|{c[1][0]},{c[1][1]}": f"{REP[c]}" for c in C}, open("twc18_classreps.json", "w"))
