import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(17)
def Dmin(Z):
    W=Z*(Z.T@Z@Z.T).T; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    def f(l):  # alpha_ij = a_ij^2 = z_ij*exp(l_ij), beta=z_ij*exp(-l_ij)
        al=Z*np.exp(l.reshape(2,2)); be=Z*np.exp(-l.reshape(2,2))
        g=al.sum(1); h=be.sum(0); return (g@W@h-T3)/T3
    best=min(minimize(f,rng.normal(size=4),method='BFGS').fun for _ in range(5))
    return best, f(np.zeros(4))
res=[];res0=[]
for t in range(3000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.5,3)
    if t%4==0: Z[rng.integers(2),rng.integers(2)]=0
    b,b0=Dmin(Z); res.append(b); res0.append(b0)
res=np.array(res);print("min over factorizations, min over Z:",res.min()," #<0:",(res<-1e-9).sum())
print("with a=b=sqrt(z) (row/col sums):",min(res0))
i=np.argmin(res);print("worst ratio",res[i])
