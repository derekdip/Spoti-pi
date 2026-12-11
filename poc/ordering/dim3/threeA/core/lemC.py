import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(22)
def val(x,signed):
    g=np.exp(x[:2]);h=np.exp(x[2:4]);M=x[4:8].reshape(2,2)
    if not signed: M=np.abs(M)
    M=M/np.linalg.norm(M,2)          # boundary: ||M||=1 (minimum is there)
    Z=np.diag(np.sqrt(g))@M@np.diag(np.sqrt(h))
    W=Z*(Z@Z.T@Z); T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    return (g@W@h)/T3-1
for signed in (True,False):
    best=np.inf
    for s in range(300):
        r=minimize(val,rng.normal(size=8),args=(signed,),method='Nelder-Mead',options={'maxiter':8000,'fatol':1e-15,'xatol':1e-12})
        if r.fun<best:best=r.fun;bx=r.x
    print("signed Z" if signed else "Z>=0","min LHS/T3-1 =",best)
from mpmath import mp, matrix, mpf, sqrt, exp
mp.dps=50
x=bx; g=[exp(mpf(t)) for t in x[:2]]; h=[exp(mpf(t)) for t in x[2:4]]
M=np.abs(x[4:8].reshape(2,2)); print("g",[float(t) for t in g],"h",[float(t) for t in h]); print("M raw",M)
Mm=matrix(M.tolist()); s=mp.sqrt(max(mp.eig(Mm.T*Mm)[0],key=lambda z:mp.re(z)).real); Mm=Mm/s
Z=matrix(2,2)
for i in range(2):
    for j in range(2): Z[i,j]=sqrt(g[i])*Mm[i,j]*sqrt(h[j])
ZZ=Z*Z.T; Y=ZZ*Z; T3=sum((ZZ**3)[i,i] for i in range(2))
L=sum(g[i]*h[j]*Z[i,j]*Y[i,j] for i in range(2) for j in range(2))
print("50-digit LHS/T3-1 =",mp.nstr(L/T3-1,12)); print("Z=",Z)
