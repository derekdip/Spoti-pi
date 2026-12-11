import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(25)
def ratio(x):
    M=np.abs(x[:4]).reshape(2,2); M=M/np.linalg.norm(M,2)/(1+np.exp(-x[5]))**0  # norm exactly 1 (worst? test also <1 below)
    h=np.array([1,np.exp(np.clip(x[4],-30,30))]); Dh=np.diag(h)
    B=M@Dh@M.T; R=M@Dh@(np.eye(2)-M.T@M)@Dh@M.T
    if R[0,1]>=0: return 0.0
    return -(-R[0,1])/(B[0,1]*np.sqrt(B[0,0]*B[1,1])+1e-300)   # want >= -8
best=0
for s in range(400):
    r=minimize(ratio,rng.normal(size=6)*2,method='Nelder-Mead',options={'maxiter':6000,'fatol':1e-14,'xatol':1e-12})
    best=min(best,r.fun)
print("min of -|R12|/(B12 sqrt(B11 B22)) over nonneg contractions (norm 1):",best,"  need >= -8")
vals=[ratio(rng.normal(size=6)*3) for _ in range(200000)]; print("random min:",min(vals))
