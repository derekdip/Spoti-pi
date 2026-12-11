import numpy as np
rng=np.random.default_rng(5); tot=0; bad=0; worst=0
for t in range(300000):
    Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,3)
    for _ in range(rng.integers(0,4)): Y[rng.integers(3),rng.integers(3)]=0
    ev=np.linalg.eigvals(Y)
    if np.abs(ev.imag).max()>1e-10 or ev.real.min()<0: continue
    tot+=1; l=np.linalg.eigvalsh((Y+Y.T)/2)
    r=(l[0]+l[1])/np.trace(Y)
    if r<0: bad+=1
    worst=min(worst,r)
print("nonneg real spectrum:",tot," lam_min+lam_mid(S)<0 in",bad,"worst ratio",worst)
