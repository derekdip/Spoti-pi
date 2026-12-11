# Is tr(Y^T Y^T Y) >= tr(Y^3) for entrywise-nonnegative Y with real nonnegative spectrum?
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(4)
def gap(Y): return np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y)
for d in (3,4):
    kept=0; bad=0; worst=9
    for t in range(300000):
        Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,4)
        ev=np.linalg.eigvals(Y)
        if np.max(np.abs(ev.imag))>1e-9*np.abs(ev).max() or ev.real.min()< -1e-12*np.abs(ev).max(): continue
        kept+=1; r=gap(Y)/np.trace(Y@Y@Y); worst=min(worst,r); bad+=r< -1e-12
    print(f"d={d}: real-nonneg-spectrum samples {kept}, violations {bad}, worst rel {worst:.3e}",flush=True)
