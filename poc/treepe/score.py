"""TREE-1 scorer, frozen with docs/math-track-tree1-prereg.md before the scored seeds (1, 2, 3) ran."""
import json, glob
from collections import defaultdict
from pathlib import Path
import numpy as np
RES = Path(__file__).resolve().parents[1] / "results" / "tree1"
SEEDS = (1, 2, 3); TASKS = ("parent", "grandparent", "sibling")
def main():
    runs = {}
    for f in glob.glob(str(RES / "*.json")):
        r = json.load(open(f))
        if r["seed"] in SEEDS: runs[(r["task"], r["kind"], r["seed"])] = r
    arms = ("none", "seq", "dist", "compact", "hyp32", "hyp64", "hypnorm")
    out = []; p = out.append
    p(f"runs loaded: {len(runs)} (expected {len(TASKS) * len(arms) * len(SEEDS)})")
    acc = lambda t, a, D: float(np.mean([runs[(t, a, s)]["acc"][str(D)] for s in SEEDS]))
    p("\n## accuracy (mean over seeds) at test depth 4 / 6 / 8 (trained on depth <= 4)\n")
    p("| arm | " + " | ".join(TASKS) + " | mean at depth 8 |"); p("|---" * (len(TASKS) + 2) + "|")
    m8 = {}
    for a in arms:
        m8[a] = float(np.mean([acc(t, a, 8) for t in TASKS]))
        p(f"| {a} | " + " | ".join(" / ".join(f"{acc(t, a, D):.3f}" for D in (4, 6, 8)) for t in TASKS) + f" | {m8[a]:.3f} |")
    nonfinite = [k for k, r in runs.items() if not all(v for kk, v in r["acc"].items() if kk.startswith("finite"))]
    p(f"\nruns with non-finite logits at any test depth: {len(nonfinite)} {nonfinite[:6]}")
    T1 = m8["compact"] >= 0.95
    T2 = m8["hyp64"] <= m8["compact"] - 0.10
    T3 = m8["hyp64"] - m8["hyp32"] <= 0.05
    T4 = m8["hypnorm"] >= m8["compact"] - 0.02
    T5 = m8["dist"] < m8["compact"] and m8["seq"] < m8["compact"]
    p("\n## bars\n")
    p(f"T1 compact mean depth-8 accuracy >= 0.95: {m8['compact']:.3f}: {'PASS' if T1 else 'FAIL'}")
    p(f"T2 hyp64 at least 0.10 below compact at depth 8: {m8['hyp64']:.3f} vs {m8['compact']:.3f}: {'PASS' if T2 else 'FAIL'}")
    p(f"T3 hyp64 - hyp32 <= 0.05 at depth 8 (numerics are not the cause): {m8['hyp64'] - m8['hyp32']:+.3f}: {'PASS' if T3 else 'FAIL'}")
    p(f"T4 hypnorm within 0.02 of compact at depth 8 (normalisation rescues): {m8['hypnorm']:.3f} vs {m8['compact']:.3f}: {'PASS' if T4 else 'FAIL'}")
    p(f"T5 dist and seq below compact at depth 8: {m8['dist']:.3f}, {m8['seq']:.3f} vs {m8['compact']:.3f}: {'PASS' if T5 else 'FAIL'}")
    p("\n## verdict\n"); p(" ".join(f"{n} {'PASS' if v else 'FAIL'};" for n, v in (("T1", T1), ("T2", T2), ("T3", T3), ("T4", T4), ("T5", T5))))
    txt = "\n".join(out); print(txt); (RES.parent / "tree1_report.md").write_text("# TREE-1 report (frozen scorer output)\n\n" + txt + "\n")
if __name__ == "__main__": main()
