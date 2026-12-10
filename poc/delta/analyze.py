"""Stage 0 #8 analysis: density at fixed perplexity cost (+1%, +2%, +5%).
For each method, walk tau upward; at the first tau whose ppl increase exceeds the
target, linearly interpolate density between it and the previous point (previous
point at tau=0 is (ppl=dense, density=1)). Pre-registered criterion: +2%."""
import json, os, sys
MODELS = [("gpt2", "GPT-2"), ("pythia-160m", "Pythia-160m")]
def load(m):
    runs, dense = [], None
    for f in (f"delta_{m}.json", f"negspace_{m}.json"):
        if os.path.exists(f):
            d = json.load(open(f)); dense = d["dense"]; runs += d["runs"]
    return dense, runs
def at(dense, rs, target, key=lambda r: r["density"]):
    rs = sorted(rs, key=lambda r: r["tau"]); prev = (0.0, 1.0)
    for r in rs:
        inc = r["ppl"] / dense - 1
        if inc > target:
            (i0, d0), i1, d1 = prev, inc, key(r)
            return d0 + (d1 - d0) * (target - i0) / (i1 - i0)
        prev = (max(inc, 0.0), key(r))
    return None
out = {}
for m, lab in MODELS:
    dense, runs = load(m)
    if not runs: continue
    meths = sorted({r["method"] for r in runs}); print(f"\n{lab} dense ppl {dense:.4f}")
    for tgt in (0.01, 0.02, 0.05):
        row = {me: at(dense, [r for r in runs if r["method"] == me], tgt) for me in meths}
        out.setdefault(lab, {})[tgt] = row
        v = row.get("V")
        print(f"  +{int(tgt*100)}%: " + "  ".join(f"{me} {x:.3f}" + (f" ({x/v:.2f}xV)" if v and me != "V" else "") for me, x in row.items() if x is not None))
    kinds = sorted(runs[0]["kinds"])
    for me in meths:
        rs = [r for r in runs if r["method"] == me]
        print(f"  {me} per-kind @+2%: " + ", ".join(f"{k} {at(dense, rs, 0.02, key=lambda r, k=k: r['kinds'][k]):.3f}" for k in kinds))
print("\nC1 / addendum criterion (density <= 0.7 x V at +2% on both models):")
for me in ("D", "M", "P"):
    ok = [out[l][0.02].get(me) is not None and out[l][0.02][me] <= 0.7 * out[l][0.02]["V"] for l in out]
    print(f"  {me}: {'PASS' if len(ok) == 2 and all(ok) else 'FAIL' if len(ok)==2 else 'incomplete'} {ok}")
