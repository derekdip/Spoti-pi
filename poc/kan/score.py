"""KAN-1 scorer, frozen with the preregistration (docs/math-track-kan1-prereg.md) before the scored seeds ran.

Per run: the curve of test RMSE at the eight budgets. Per (task, arm): S = mean over seeds of the mean over budgets
of ln(min(test RMSE, 10)). A beats B on a task when S_A < S_B - 0.02 (about 2% RMSE); within 0.02 is a tie."""
import json, glob, math, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parents[1] / "results" / "kan1"
SEEDS = (1, 2, 3)
MARGIN = 0.02
HAT_ARMS = ("dyadic", "farey", "mixed", "full")


def load():
    runs = {}
    for f in glob.glob(str(RES / "*.json")):
        r = json.load(open(f))
        if r["seed"] in SEEDS:
            runs[(r["task"], r["arm"], r["seed"])] = r
    return runs


def curve(r):
    return [s["test_rmse"] for s in r["stages"] if s.get("budget")]


def S(runs, task, arm):
    v = [np.mean([math.log(min(x, 10.0)) if math.isfinite(x) else math.log(10.0) for x in curve(runs[(task, arm, s)])]) for s in SEEDS]
    return float(np.mean(v))


def wins(runs, tasks, a, b):
    w = t = l = 0; per = {}
    for task in tasks:
        d = S(runs, task, a) - S(runs, task, b); per[task] = d
        if d < -MARGIN: w += 1
        elif d > MARGIN: l += 1
        else: t += 1
    return w, t, l, per


def stop_regret(r, rule):
    """Regret of a stopping rule: test RMSE of the chosen model minus the curve's minimum (initial model included)."""
    st = r["stages"]                       # st[0] is the initial model, st[1..8] the budgets
    errs = [s["test_rmse"] for s in st]
    choice = len(st) - 1
    for k in range(1, len(st)):
        s = st[k]
        if rule == "null" and "null" in s and s["q_top"] <= max(s["null"]):
            choice = k - 1; break
        if rule == "one_percent" and "train_mse" in s and st[k - 1]["train_mse"] - s["train_mse"] < 0.01 * st[k - 1]["train_mse"]:
            choice = k - 1; break
    return errs[choice] - min(errs), choice


def main():
    runs = load()
    tasks = sorted({k[0] for k in runs})
    arms = sorted({k[1] for k in runs})
    missing = [(t, a, s) for t in tasks for a in arms for s in SEEDS if (t, a, s) not in runs]
    out = []
    p = out.append
    p(f"runs loaded: {len(runs)}; tasks {len(tasks)}; arms {arms}; missing {len(missing)}")
    if missing:
        p(f"MISSING: {missing[:10]}")
    # scores table
    p("\n## S = mean over seeds and budgets of ln(test RMSE) (lower is better)\n")
    p("| task | " + " | ".join(arms) + " |"); p("|---" * (len(arms) + 1) + "|")
    for t in tasks:
        sc = {a: S(runs, t, a) for a in arms}; best = min(sc.values())
        p(f"| {t} | " + " | ".join(("**%.3f**" if sc[a] == best else "%.3f") % sc[a] for a in arms) + " |")
    # B1 robustness
    ev = defaultdict(int); stages = defaultdict(int); degrade = defaultdict(int); nr = defaultdict(int)
    for (t, a, s), r in runs.items():
        ev[a] += r["collapse_events"]; stages[a] += 7 if a in ("uniform", "quantile") else 8
        c = curve(r); nr[a] += 1
        if c[-1] > 2 * min(c): degrade[a] += 1
    p("\n## B1 robustness\n")
    for a in arms:
        p(f"- {a}: collapse events {ev[a]} of {stages[a]} refinement stages ({100*ev[a]/max(stages[a],1):.1f}%); "
          f"runs ending above 2x their own best {degrade[a]} of {nr[a]}")
    hat_ev = sum(ev[a] for a in HAT_ARMS); hat_st = sum(stages[a] for a in HAT_ARMS)
    b1 = hat_ev <= 0.02 * hat_st and hat_ev < ev["uniform"] + ev["quantile"]
    p(f"B1: hat arms {hat_ev}/{hat_st} events (bar <= 2% and fewer than the spline arms' {ev['uniform'] + ev['quantile']}): {'PASS' if b1 else 'FAIL'}")
    # B2..B5
    def bar(name, a, b, need, kind="win"):
        w, t, l, per = wins(runs, tasks, a, b)
        val = w if kind == "win" else w + t
        ok = val >= need
        p(f"{name}: {a} vs {b}: wins {w}, ties {t}, losses {l} -> {'wins' if kind == 'win' else 'wins+ties'} {val} (bar >= {need}): {'PASS' if ok else 'FAIL'}")
        return ok, per
    p("\n## B2-B5\n")
    b2, _ = bar("B2", "dyadic", "uniform", 10)
    d_s1 = S(runs, "S1_rational_kinks", "farey") - S(runs, "S1_rational_kinks", "dyadic")
    w, t, l, _ = wins(runs, tasks, "dyadic", "farey")
    b3a = d_s1 < -MARGIN; b3b = w >= 12
    p(f"B3a: farey beats dyadic on S1_rational_kinks (S diff {d_s1:+.3f}, bar < -{MARGIN}): {'PASS' if b3a else 'FAIL'}")
    p(f"B3b: dyadic beats farey on {w} of {len(tasks)} tasks (bar >= 12): {'PASS' if b3b else 'FAIL'}")
    b4a, _ = bar("B4a", "mixed", "dyadic", 12, kind="wintie")
    b4b, _ = bar("B4b", "mixed", "farey", 12)
    b5, _ = bar("B5", "full", "mixed", 10)
    # by task family
    p("\n## by family: wins-ties-losses\n")
    fam = {"synthetic": [t for t in tasks if t.startswith("S")], "feynman": [t for t in tasks if t.startswith("F")], "real": [t for t in tasks if t.startswith("R")]}
    for a, b in (("dyadic", "uniform"), ("dyadic", "quantile"), ("mixed", "dyadic"), ("mixed", "farey"), ("full", "mixed"), ("farey", "dyadic")):
        p(f"- {a} vs {b}: " + "; ".join(f"{k} {wins(runs, v, a, b)[0]}-{wins(runs, v, a, b)[1]}-{wins(runs, v, a, b)[2]}" for k, v in fam.items()))
    # B6 stopping
    p("\n## B6 stopping (dyadic, farey, mixed runs)\n")
    reg = defaultdict(list)
    for (t, a, s), r in runs.items():
        if a in ("dyadic", "farey", "mixed"):
            for rule in ("null", "one_percent", "never"):
                reg[rule].append(stop_regret(r, rule)[0])
    for rule in ("null", "one_percent", "never"):
        v = np.array(reg[rule]); p(f"- {rule}: mean regret {v.mean():.4f}, median {np.median(v):.4f}, zero-regret share {np.mean(v < 1e-12):.2f} (n={len(v)})")
    b6 = np.mean(reg["null"]) < np.mean(reg["never"]) and np.mean(reg["null"]) < np.mean(reg["one_percent"])
    p(f"B6: null stop's mean regret below never-stop and one-percent: {'PASS' if b6 else 'FAIL'}")
    # oracle (best budget) per arm, for reference
    p("\n## reference: best test RMSE over budgets, median over runs by family\n")
    for a in arms:
        p(f"- {a}: " + "; ".join(f"{k} {np.median([min(curve(runs[(t, a, s)])) for t in v for s in SEEDS]):.4f}" for k, v in fam.items()))
    p("\n## verdict\n")
    p(" ".join(f"{n} {'PASS' if v else 'FAIL'};" for n, v in (("B1", b1), ("B2", b2), ("B3a", b3a), ("B3b", b3b), ("B4a", b4a), ("B4b", b4b), ("B5", b5), ("B6", b6))))
    txt = "\n".join(out)
    print(txt)
    (RES.parent / "kan1_report.md").write_text("# KAN-1 report (frozen scorer output)\n\n" + txt + "\n")


if __name__ == "__main__":
    main()
