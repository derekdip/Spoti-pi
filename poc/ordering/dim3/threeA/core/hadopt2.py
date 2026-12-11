import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(20)
def obj(l,Z,W):
    x=np.exp(l[:2]);y=np.exp(l[2:])
    return np.sum(W*np.outer(x*(Z@y),(Z.T@(1/x))/y))
vals=[]
for t in range(400):
    Z=np.abs(rng.normal(size=(2,2)))+0.05
    W=Z*(Z.T@Z@Z.T).T; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    r=min((minimize(obj,rng.normal(size=4)*0.5,args=(Z,W),method='Nelder-Mead',options={'xatol':1e-13,'fatol':1e-16,'maxiter':20000}) for _ in range(4)),key=lambda r:r.fun)
    vals.append(r.fun/T3-1)
v=np.array(vals); print("quantiles of min/T3-1:",np.quantile(v,[0,0.1,0.25,0.5,0.75,1]))
print("fraction < 1e-8:",(v<1e-8).mean())
