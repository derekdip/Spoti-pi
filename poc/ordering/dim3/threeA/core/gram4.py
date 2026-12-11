import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(10)
def Dg(G):
    Gp,X,Gn=G[:2,:2],G[:2,2:],G[2:,2:]; XX=X@X.T
    return np.trace(XX@Gp@X@Gn@X.T)-np.trace(XX@XX@XX)
def Dpn(V):  # V: 4 vectors as columns (p1,p2,n1,n2)
    P=V[:,:2]@V[:,:2].T; N=V[:,2:]@V[:,2:].T
    return np.trace(P@N@P@P@N@N)-np.trace(np.linalg.matrix_power(P@N,3))
V=np.abs(rng.normal(size=(3,4))); print("identity check:",Dpn(V),Dg(V.T@V))
def run(dim,nonneg,trials=150):
    best=np.inf
    for s in range(trials):
        def f(x):
            V=x.reshape(dim,4); V=np.abs(V) if nonneg else V
            V=V/np.linalg.norm(V,axis=0,keepdims=True).clip(1e-12)  # normalize vectors (D is homogeneous deg 6 in p's... use scale-free)
            G=V.T@V; Gp,X,Gn=G[:2,:2],G[:2,2:],G[2:,2:]
            C=G[:2,2:]
            return Dg(G)
        r=minimize(f,rng.normal(size=dim*4)*rng.uniform(.3,3),method='Nelder-Mead',options={'maxiter':8000,'fatol':1e-16,'xatol':1e-12})
        best=min(best,r.fun)
    return best
for dim in (3,4):
    for nn in (False,True):
        print("vectors in R^%d, nonneg=%s: min D = %.3e"%(dim,nn,run(dim,nn)),flush=True)
