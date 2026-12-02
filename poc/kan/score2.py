"""KAN-2 scorer, frozen with docs/math-track-kan2-prereg.md before the scored seeds (4, 5, 6) ran.
S and the 0.02 margin are KAN-1's (score.py)."""
import json, glob, math, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
import score as S1
RES = Path(__file__).resolve().parents[1] / "results" / "kan2"
SEEDS = (4, 5, 6)
S1.RES, S1.SEEDS = RES, SEEDS

def main():
    runs = S1.load(); tasks = sorted({k[0] for k in runs}); arms = sorted({k[1] for k in runs})
    missing = [(t, a, s) for t in tasks for a in arms for s in SEEDS if (t, a, s) not in runs]
    out = []; p = out.append
    p(f"runs loaded: {len(runs)}; tasks {len(tasks)}; arms {arms}; missing {len(missing)}")
    p("\n## S = mean over seeds and budgets of ln(test RMSE) (lower is better)\n")
    p("| task | " + " | ".join(arms) + " |"); p("|---" * (len(arms) + 1) + "|")
    sc = {(t, a): S1.S(runs, t, a) for t in tasks for a in arms}
    for t in tasks:
        best = min(sc[(t, a)] for a in arms)
        p(f"| {t} | " + " | ".join(("**%.3f**" if sc[(t, a)] == best else "%.3f") % sc[(t, a)] for a in arms) + " |")
    smooth = [t for t in tasks if t[0] in "SF"]; real = [t for t in tasks if t.startswith("R")]
    def wtl(ts, a, b): w, t_, l, _ = S1.wins(runs, ts, a, b); return w, t_, l
    p("\n## bars\n")
    w, t_, l = wtl(smooth, "cubic", "quantile"); c1 = w + t_ >= 8
    p(f"C1: cubic vs quantile on the 12 smooth tasks: {w}-{t_}-{l}; wins+ties {w+t_} (bar >= 8): {'PASS' if c1 else 'FAIL'}")
    w, t_, l = wtl(real, "cubic", "uniform"); w2, t2, l2 = wtl(real, "cubic", "dyadic")
    c2 = w >= 5 and w2 + t2 >= 4
    p(f"C2: real data: cubic vs uniform {w}-{t_}-{l} (bar wins >= 5); cubic vs dyadic {w2}-{t2}-{l2} (bar wins+ties >= 4): {'PASS' if c2 else 'FAIL'}")
    deg = defaultdict(int); n = defaultdict(int); ev = defaultdict(int)
    for (t, a, s), r in runs.items():
        c = S1.curve(r); n[a] += 1; ev[a] += r["collapse_events"]
        if c[-1] > 2 * min(c): deg[a] += 1
    c3 = deg["cubic"] <= 2
    p(f"C3: cubic runs ending above 2x their own best: {deg['cubic']} of {n['cubic']} (bar <= 2): {'PASS' if c3 else 'FAIL'}")
    p("    (all arms: " + ", ".join(f"{a} {deg[a]}/{n[a]}, collapse events {ev[a]}" for a in arms) + ")")
    near = sum(1 for t in tasks if sc[(t, "cubic")] <= min(sc[(t, a)] for a in arms) + S1.MARGIN)
    c4 = near >= 12
    p(f"C4: cubic within 0.02 of the best arm on {near} of {len(tasks)} tasks (bar >= 12): {'PASS' if c4 else 'FAIL'}")
    reg = defaultdict(list)
    for (t, a, s), r in runs.items():
        if a == "cubic":
            for rule in ("null", "one_percent", "never"): reg[rule].append(S1.stop_regret(r, rule)[0])
    for rule in ("null", "one_percent", "never"):
        v = np.array(reg[rule]); p(f"    {rule}: mean regret {v.mean():.4f}, median {np.median(v):.4f}, zero-regret share {np.mean(v < 1e-12):.2f} (n={len(v)})")
    c5 = np.mean(reg["null"]) < np.mean(reg["never"]) and np.mean(reg["null"]) < np.mean(reg["one_percent"])
    p(f"C5: null stop's mean regret on cubic runs below never-stop and one-percent: {'PASS' if c5 else 'FAIL'}")
    p("\n## by family: wins-ties-losses\n")
    fam = {"synthetic": [t for t in tasks if t.startswith("S")], "feynman": [t for t in tasks if t.startswith("F")], "real": real}
    for a, b in (("cubic", "quantile"), ("cubic", "uniform"), ("cubic", "dyadic"), ("dyadic", "uniform"), ("dyadic", "quantile")):
        p(f"- {a} vs {b}: " + "; ".join(f"{k} {'-'.join(map(str, wtl(v, a, b)))}" for k, v in fam.items()))
    p("\n## reference: best test RMSE over budgets, median over runs by family\n")
    for a in arms:
        p(f"- {a}: " + "; ".join(f"{k} {np.median([min(S1.curve(runs[(t, a, s)])) for t in v for s in SEEDS]):.4f}" for k, v in fam.items()))
    p("\n## verdict\n")
    p(" ".join(f"{k} {'PASS' if v else 'FAIL'};" for k, v in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5))))
    txt = "\n".join(out); print(txt)
    (RES.parent / "kan2_report.md").write_text("# KAN-2 report (frozen scorer output)\n\n" + txt + "\n")

if __name__ == "__main__":
    main()
