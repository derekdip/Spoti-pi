# search PD P,Q with tr(P Q P^2 Q^2) < 0 (Hillar-Johnson), d=3,4; via random ill-conditioned + local opt of normalized trace
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
rng=np.random.default_rng(7)
def sym(x,d):
    S=np.zeros((d,d)); S[np.triu_indices(d)]=x; return S+S.T-np.diag(np.diag(S))
def f(x,d):
    k=d*(d+1)//2; P=expm(sym(x[:k],d)); Q=expm(sym(x[k:],d))
    return np.trace(P@Q@P@P@Q@Q)/np.trace(P@P@P@Q@Q@Q)
for d in (3,4):
    k=d*(d+1)//2; best=np.inf; bx=None
    for _ in range(400):
        x=rng.normal(size=2*k)*rng.uniform(1,5)
        r=minimize(f,x,args=(d,),method='L-BFGS-B',options={'maxiter':2000})
        if r.fun<best: best=r.fun; bx=r.x
    print("d",d,"min tr(PQP^2Q^2)/tr(P^3Q^3) =",best,flush=True)
    np.save(f"hj_d{d}.npy",bx)
