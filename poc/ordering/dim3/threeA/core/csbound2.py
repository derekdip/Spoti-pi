import numpy as np
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(19); worst=np.inf; neg=0; N=60000; wz=None
def m1(Wa,Wb,za,zb,c):
    if c==0: return Wa*za**2+Wb*zb**2
    f=lambda s: Wa*(za+np.exp(s))**2+Wb*(zb+c*np.exp(-s))**2
    return min(minimize_scalar(f,bounds=(-40,40),method='bounded',options={'xatol':1e-12}).fun, f(-40), f(40))
for t in range(N):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.2,4)
    if t%5==0: Z[rng.integers(2),rng.integers(2)]=0
    Z/=Z.max()
    W=Z*(Z.T@Z@Z.T).T; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    L=m1(W[0,0],W[1,1],Z[0,0],Z[1,1],Z[0,1]*Z[1,0])+m1(W[0,1],W[1,0],Z[0,1],Z[1,0],Z[0,0]*Z[1,1])
    r=L/T3-1
    if r<worst: worst=r; wz=Z.copy()
    neg+=r<-1e-9
print("decoupled bound: min (L/T3-1) =",worst," violations:",neg,"/",N); print(wz)
