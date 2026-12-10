"""Stage 0 #8 addendum arms M (mean background) and P (EMA-predicted background); see prereg addendum.
Based on delta_lm.py. (docs/app-stage0-delta-prereg.md): delta vs value sparsity in token-by-token LM decoding."""
import torch, math, json, sys, time
import pandas as pd
from huggingface_hub import hf_hub_download
from transformers import AutoTokenizer, AutoModelForCausalLM
torch.set_num_threads(4); torch.set_grad_enabled(False)
MODEL = sys.argv[1]
tok = AutoTokenizer.from_pretrained(MODEL); model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32).eval()
txt = "\n".join(pd.read_parquet(hf_hub_download("Salesforce/wikitext", "wikitext-2-raw-v1/test-00000-of-00001.parquet", repo_type="dataset"))["text"])
ids = tok(txt, return_tensors="pt").input_ids[0]
W = 512; evalw = [ids[i * W:(i + 1) * W] for i in range(4)]; calib = ids[4 * W:5 * W]
# ---- wrap linear layers in attention/MLP blocks
from transformers.pytorch_utils import Conv1D
targets = []
for name, mod in model.named_modules():
    if isinstance(mod, (torch.nn.Linear, Conv1D)) and any(k in name for k in ("attn", "mlp", "attention")):
        targets.append((name, mod))
LAM = 0.3
class Ctl: method = "dense"; tau = 0.0
ctl = Ctl(); stats = {}
def wmat(mod):  # (in, out) matrix and bias
    return (mod.weight if isinstance(mod, Conv1D) else mod.weight.t()), mod.bias
for name, mod in targets:
    Wt, b = wmat(mod); din, dout = Wt.shape
    st = dict(rms2=0.0, n=0, sum=None, xh=None, yh=None, xref=None, yref=None, applied=0.0, steps=0, din=din, dout=dout, kind=name.split(".")[-1])
    stats[name] = st
    def fwd(x, mod=mod, st=st, Wt=Wt, b=b):
        xs = x.reshape(-1, x.shape[-1])
        if ctl.method == "calib":
            st["rms2"] += float((xs ** 2).mean()) * xs.shape[0]; st["n"] += xs.shape[0]
            st["sum"] = xs.sum(0) if st["sum"] is None else st["sum"] + xs.sum(0)
            y = xs @ Wt
        elif ctl.method == "dense":
            y = xs @ Wt
        else:
            assert xs.shape[0] == 1
            thr = ctl.tau * st["rms"]; v = xs[0]
            if ctl.method == "M":
                d = v - st["mu"]; m = d.abs() > thr if thr > 0 else torch.ones_like(v, dtype=torch.bool)
                y = (st["Wmu"] + (d * m) @ Wt)[None]; st["applied"] += float(m.float().mean())
            else:  # P: EMA prediction of the input, surprise applied; W xh maintained from past outputs at no column cost
                if st["xh"] is None: st["xh"] = torch.zeros_like(v); st["yh"] = torch.zeros(Wt.shape[1])
                d = v - st["xh"]; m = d.abs() > thr if thr > 0 else torch.ones_like(v, dtype=torch.bool)
                dm = d * m; yfull = st["yh"] + dm @ Wt; r = st["xh"] + dm
                st["xh"] = (1 - LAM) * st["xh"] + LAM * r; st["yh"] = (1 - LAM) * st["yh"] + LAM * yfull
                y = yfull[None]; st["applied"] += float(m.float().mean())
            st["steps"] += 1
        if b is not None: y = y + b
        return y.reshape(*x.shape[:-1], y.shape[-1])
    mod.forward = fwd
def reset():
    for st in stats.values(): st["xh"] = None; st["yh"] = None
def ppl_stepwise(windows):
    nll = 0.0; cnt = 0
    for w in windows:
        reset(); past = None
        for t in range(len(w) - 1):
            out = model(w[t:t + 1][None], past_key_values=past, use_cache=True); past = out.past_key_values
            nll -= float(torch.log_softmax(out.logits[0, -1], -1)[w[t + 1]]); cnt += 1
    return math.exp(nll / cnt)
def density():
    num = sum(st["applied"] / max(st["steps"], 1) * st["din"] * st["dout"] for st in stats.values()); den = sum(st["din"] * st["dout"] for st in stats.values())
    return num / den
def clear():
    for st in stats.values(): st["applied"] = 0.0; st["steps"] = 0
ctl.method = "calib"; model(calib[None])
for name, mod in targets:
    st = stats[name]; st["rms"] = math.sqrt(st["rms2"] / st["n"]); st["mu"] = st["sum"] / st["n"]; st["Wmu"] = st["mu"] @ wmat(mod)[0]
ctl.method = "dense"
t0 = time.time(); dense = ppl_stepwise(evalw); print(MODEL, "dense ppl", round(dense, 4), f"({time.time() - t0:.0f}s)", flush=True)
res = dict(model=MODEL, dense=dense, runs=[])
# C0
for meth in ("M", "P"):
    ctl.method, ctl.tau = meth, 0.0; clear(); p = ppl_stepwise(evalw[:1]); ctl.method = "dense"; pd_ = ppl_stepwise(evalw[:1])
    print(f"C0 {meth} tau=0: ppl {p:.6f} vs dense(window 1) {pd_:.6f} rel {abs(p / pd_ - 1):.2e}", flush=True)
for meth in ("M", "P"):
    for tau in (0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0):
        ctl.method, ctl.tau = meth, tau; clear(); p = ppl_stepwise(evalw); d = density()
        kinds = {}
        for st in stats.values():
            k = st["kind"]; a = kinds.setdefault(k, [0.0, 0.0]); a[0] += st["applied"] / max(st["steps"], 1) * st["din"] * st["dout"]; a[1] += st["din"] * st["dout"]
        res["runs"].append(dict(method=meth, tau=tau, ppl=p, density=d, kinds={k: v[0] / v[1] for k, v in kinds.items()}))
        print(f"{meth} tau={tau}: ppl {p:.3f} (+{100 * (p / dense - 1):.2f}%) density {d:.3f} by kind " + ", ".join(f"{k} {v[0] / v[1]:.2f}" for k, v in kinds.items()), flush=True)
json.dump(res, open(f"negspace_{MODEL.split('/')[-1]}.json", "w"), indent=1)
