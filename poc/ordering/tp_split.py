import numpy as np, itertools
exec(open('tp_refine.py').read().split("def gen_tp2_not_tp3")[0])
def mk(d,sym,srt):
    def g():
        k=(d-1)**2*(1 if sym else 2)+d
        B=tp_from(rng.normal(size=k),d,sym); h=rng.uniform(-2,2,d); h=np.sort(h) if srt else h
        return np.diag(np.exp(h)),B
    return g
for d in (3,4):
    for sym in (True,False):
        for srt in (True,False):
            run(f"d={d} B symmetric={sym} fields monotone={srt}",mk(d,sym,srt),N=700)
