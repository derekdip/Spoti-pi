"""One TWC-2 case: prints JSON {obj, p, d, ...}."""
import sys, json, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(6 * 10**9, silent=True)
pari('read("twc2.gp")')
obj, p, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); t0 = time.time()
rF = pari(f"locrank(fieldF({p},{d}), {p}, {d})")
out = dict(obj=obj, p=p, d=d, clF=[int(c) for c in rF[0]], unitsF=int(rF[1]), rankF=int(rF[2]))
if obj == "U":
    out["def"] = (d - 1) - out["rankF"]
else:
    q = int(obj[1:]); rL = pari(f"locrank(fieldL({p},{d},{q}), {p}, {d})")
    out.update(clL=[int(c) for c in rL[0]], unitsL=int(rL[1]), rankL=int(rL[2]))
    out["def"] = d - (out["rankL"] - out["rankF"])
out["secs"] = round(time.time() - t0)
print(json.dumps(out))
