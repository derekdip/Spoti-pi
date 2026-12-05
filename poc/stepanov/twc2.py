"""TWC-2 driver (docs/twc2-prereg.md)."""
import json, subprocess, sys
from math import gcd
from sympy import primerange, divisors
bad = {k: [tuple(x) for x in v] for k, v in json.load(open("twc1.json"))["bad"].items()}
def predicted(obj, p, d):
    ks = {(n + 2) % (p - 1) for q, n in bad[obj] if q == p}
    return sum(1 for k in ks if (obj != "U" or k != 0) and d % ((p - 1) // gcd(k, p - 1)) == 0)
A = [("U", 61, 15), ("U", 277, 23), ("U", 109, 27), ("T3", 37, 9), ("T3", 53, 13), ("T7", 53, 13),
     ("T11", 41, 5), ("T11", 113, 2), ("T11", 241, 10), ("T11", 53, 13)]
explored = {("U", 61, 5), ("U", 61, 3), ("U", 13, 3), ("U", 29, 7)}
B = [(X, p, d) for p in primerange(5, 114) if p % 4 == 1 for d in divisors((p - 1) // 4) if 2 <= d <= 7
     for X in ("U", "T3", "T7", "T11") if (X, p, d) not in explored and predicted(X, p, d) == 0]
print(f"Set A: {len(A)} cases; Set B: {len(B)} cases", flush=True)
res = {"A": [], "B": []}
for tag, cases in (("B", B), ("A", A)):
    for X, p, d in cases:
        pred = predicted(X, p, d)
        try:
            r = subprocess.run([sys.executable, "twc2_case.py", X, str(p), str(d)], capture_output=True, text=True, timeout=1200)
            out = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {"error": r.stderr.strip()[-300:]}
        except subprocess.TimeoutExpired:
            out = {"error": "timeout"}
        out.update(obj=X, p=p, d=d, predicted=pred)
        res[tag].append(out)
        print(tag, json.dumps(out), flush=True)
def ok(o): return "def" in o and o["def"] == o["predicted"]
def p_in_cl(o): return any(c % o["p"] == 0 for c in o.get("clF", []) + o.get("clL", []))
ran = {t: [o for o in res[t] if "def" in o] for t in res}
verdict = dict(A=all(ok(o) for o in ran["A"]) and len(ran["A"]) > 0, B=all(ok(o) for o in ran["B"]),
               N=not any(p_in_cl(o) for o in ran["A"] + ran["B"]))
print("ran:", {t: f"{len(ran[t])}/{len(res[t])}" for t in res}, "| mismatches:", [o for t in res for o in ran[t] if not ok(o)])
print("verdict:", verdict)
json.dump(dict(results=res, verdict=verdict), open("twc2.json", "w"), indent=1)
