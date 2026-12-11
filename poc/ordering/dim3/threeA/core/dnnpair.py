# Is tr(P N P^2 N^2) >= tr((PN)^3) for all DNN pairs (P,N)?  (CP class reduces to this with P=M^T A M, N=M^T M)
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(11)
def val(P,N): return np.trace(P@N@P@P@N@N)/np.trace(P@N@P@N@P@N)-1
for d in (2,3,4):
    bad=0;worst=1
    for t in range(100000):
        X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,4); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,4)
        P=X@X.T; N=Y@Y.T
        v=val(P,N); worst=min(worst,v); bad+=v< -1e-12
    print("d",d,"random CP pairs: violations",bad,"min",worst,flush=True)
    def f(z):
        X=np.exp(z[:d*d].reshape(d,d)); Y=np.exp(z[d*d:].reshape(d,d)); return val(X@X.T,Y@Y.T)
    best=1
    for t in range(300):
        r=minimize(f,rng.normal(size=2*d*d)*rng.uniform(1,4),method='L-BFGS-B',options={'maxiter':3000})
        best=min(best,r.fun)
    print("   adversarial min",best,flush=True)
