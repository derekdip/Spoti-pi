import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(8)
Pi=np.diag([0.,1,1])
def G(B):
    B2=B@B;B3=B2@B
    return np.trace(Pi@B2@Pi@B@Pi@B3)-np.trace(np.linalg.matrix_power(Pi@B2,3))
def Bof(x,rank2,nonneg):
    Y=x.reshape(3,-1)
    if rank2: Y=Y[:,:2]
    if nonneg: Y=np.abs(Y)
    B=Y@Y.T; return B/np.trace(B)
for rank2 in (False,True):
  for nonneg in (False,True):
    best=np.inf
    for s in range(150):
        f=lambda x:G(Bof(x,rank2,nonneg))
        r=minimize(f,rng.normal(size=9)*rng.uniform(.3,3),method='Nelder-Mead',options={'maxiter':5000,'fatol':1e-16,'xatol':1e-12})
        best=min(best,r.fun)
    print("rank2=%s Y>=0=%s: min G_face = %.3e"%(rank2,nonneg,best),flush=True)
