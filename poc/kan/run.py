"""Run KAN-1: every (task, arm, seed); one JSON per run in poc/results/kan1/."""
import json, os, sys, time
from pathlib import Path
from multiprocessing import Pool
ARMS = ("uniform", "quantile", "dyadic", "farey", "mixed", "full")
P_PER_EDGE = (5, 6, 8, 11, 15, 21, 29, 37)          # budget grid, in parameters per edge of the width-5 network
OUT = Path(__file__).resolve().parents[1] / "results" / "kan1"

def one(args):
    task_name, arm, seed = args
    path = OUT / f"{task_name}__{arm}__s{seed}.json"
    if path.exists():
        return path.name, "cached"
    import torch
    torch.set_num_threads(1)
    from tasks import make
    from kan import run_arm
    task = make(task_name, seed)
    d = task["Xtr"].shape[1]; E = 5 * d + 5
    t0 = time.time()
    res = run_arm(task, arm, [E * p for p in P_PER_EDGE])
    res.update(task=task_name, arm=arm, seed=seed, seconds=time.time() - t0, edges=E, budgets=[E * p for p in P_PER_EDGE])
    path.write_text(json.dumps(res))
    return path.name, "%.0fs" % res["seconds"]

if __name__ == "__main__":
    from tasks import TASKS
    seeds = [int(s) for s in sys.argv[1].split(",")]
    tasks = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "all" else TASKS
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else ARMS
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(t, a, s) for s in seeds for t in tasks for a in arms]
    jobs.sort(key=lambda j: j[0].startswith("R_california"), reverse=True)   # longest first
    with Pool(int(os.environ.get("WORKERS", 4))) as p:
        for name, msg in p.imap_unordered(one, jobs):
            print(name, msg, flush=True)
