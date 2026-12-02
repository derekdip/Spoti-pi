"""Run TREE-1: every (task, arm, seed); one JSON per run in poc/results/tree1/."""
import json, os, sys, time
from pathlib import Path
from multiprocessing import Pool
ARMS = ("none", "seq", "dist", "compact", "hyp32", "hyp64", "hypnorm")
TASKS = ("parent", "grandparent", "sibling")
OUT = Path(__file__).resolve().parents[1] / "results" / os.environ.get("TREE_OUT", "tree1")

def one(job):
    task, arm, seed = job
    path = OUT / f"{task}__{arm}__s{seed}.json"
    if path.exists(): return path.name, "cached"
    import torch; torch.set_num_threads(1)
    from treepe import run
    r = run(arm, task, seed, steps=int(os.environ.get("STEPS", 3000)))
    path.write_text(json.dumps(r))
    return path.name, "%.0fs %s loss %.3f" % (r["seconds"], " ".join(f"d{k}={v:.3f}" for k, v in r["acc"].items() if not k.startswith("finite")), r["final_loss"])

if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[1].split(",")]
    tasks = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "all" else TASKS
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else ARMS
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(t, a, s) for s in seeds for t in tasks for a in arms]
    jobs.sort(key=lambda j: j[1] in ("hyp64", "hypnorm"), reverse=True)
    with Pool(int(os.environ.get("WORKERS", 4))) as p:
        for name, msg in p.imap_unordered(one, jobs): print(name, msg, flush=True)
