"""Adversarial: minimize log F(c,p,s-p) - log F(c,p+1,s-p-1) over (i) general PD pairs, (ii) class a
(B = G G^T with B_ij >= 0 enforced by penalty-free parametrisation B = exp-free: B = N N^T with N >= 0 entrywise
is only completely positive, so we instead use SLSQP with constraints B_ij >= 0)."""
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 41)
def unpack(x,d):
    a=np.exp(x[:d]); L=np.zeros((d,d)); L[np.tril_indices(d)]=x[d:]; B=L@L.T+1e-9*np.eye(d); return np.diag(a),B
def obj(x,d,l0,l1):
    A,B=unpack(x,d); Bp=[np.linalg.matrix_power(B,k) for k in range(max(max(l0),max(l1))+1)]
    f=lambda l: np.trace(A@Bp[l[0]]@A@Bp[l[1]]@A@Bp[l[2]])
    return np.log(f(l0))-np.log(f(l1))
for (c,p,s) in [(1,0,4),(1,0,5),(2,0,5),(2,1,6),(2,0,6),(3,1,7)]:
    l0=(c,p,s-p); l1=(c,p+1,s-p-1)
    for cls in ('gen','a'):
        best=np.inf
        for d in (2,3,4):
            for _ in range(15):
                x0=rng.normal(size=d+d*(d+1)//2)
                cons=[] if cls=='gen' else [{'type':'ineq','fun':lambda x,d=d,i=i,j=j: unpack(x,d)[1][i,j]} for i in range(d) for j in range(i)]
                try:
                    r=minimize(obj,x0,args=(d,l0,l1),method='SLSQP',constraints=cons,options={'maxiter':400})
                    if np.isfinite(r.fun) and (cls=='gen' or (unpack(r.x,d)[1]>=-1e-9).all()): best=min(best,r.fun)
                except Exception: pass
        print(f"{l0} vs {l1} [{cls}]: min log-ratio {best:.3e}",flush=True)
