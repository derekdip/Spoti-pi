import numpy as np
from scipy.optimize import minimize
from mpmath import mp, matrix, mpf
mp.dps=40
rng=np.random.default_rng(23)
def build(x,signed):
    g=np.array([1,np.exp(np.clip(x[0],-30,30))]);h=np.array([1,np.exp(np.clip(x[1],-30,30))]);M=x[2:6].reshape(2,2)
    if not signed: M=np.abs(M)
    M=M/np.linalg.norm(M,2); return g,h,M
def val(x,signed):
    g,h,M=build(x,signed); Z=np.sqrt(g)[:,None]*M*np.sqrt(h)[None,:]
    W=Z*(Z@Z.T@Z); T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    return (g@W@h)/T3-1
def hp(x,signed):
    g,h,M=build(x,signed); Z=matrix((np.sqrt(g)[:,None]*M*np.sqrt(h)[None,:]).tolist())
    # renormalize M exactly to norm 1 in mp
    ZZ=Z*Z.T; Y=ZZ*Z; T3=sum((ZZ**3)[i,i] for i in range(2))
    return L/T3-1 if False else (sum(g[i]*h[j]*Z[i,j]*Y[i,j] for i in range(2) for j in range(2))/T3-1)
for signed in (True,False):
    best=np.inf
    for s in range(300):
        r=minimize(val,rng.normal(size=6)*2,args=(signed,),method='Nelder-Mead',options={'maxiter':8000,'fatol':1e-15,'xatol':1e-12})
        if r.fun<best:best=r.fun;bx=r.x
    g,h,M=build(bx,signed)
    print("signed" if signed else "Z>=0","min =",best," g2=%.3g h2=%.3g"%(g[1],h[1])); print(np.round(M,5))
