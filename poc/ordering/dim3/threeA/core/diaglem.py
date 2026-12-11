# Reduced lemma: Dg,Dh pos. diag 2x2, X>=0 2x2, X Dh^-1 X^T <= Dg  =>  tr(XX^T Dg X Dh X^T) >= tr((XX^T)^3)
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(15)
def val(x):
    g=np.exp(x[:2]);h=np.exp(x[2:4]);Z=np.abs(x[4:8]).reshape(2,2)
    s=np.linalg.norm(Z,2); Z=Z/max(s,1e-300)*min(1,1/(1+np.exp(-x[8]))) # contraction
    X=np.diag(np.sqrt(g))@Z@np.diag(np.sqrt(h)); XX=X@X.T
    D=np.trace(XX@np.diag(g)@X@np.diag(h)@X.T)-np.trace(XX@XX@XX)
    return D/np.trace(XX@XX@XX+1e-300)
best=np.inf
for s in range(400):
    r=minimize(val,rng.normal(size=9)*rng.uniform(.3,4),method='Nelder-Mead',options={'maxiter':6000,'fatol':1e-16,'xatol':1e-12})
    if r.fun<best: best=r.fun;bx=r.x
print("min D/tr((XX^T)^3) for reduced lemma:",best)
rs=np.array([val(rng.normal(size=9)*3) for _ in range(200000)]); print("random min:",rs.min()," frac<0:",(rs<-1e-12).mean())
