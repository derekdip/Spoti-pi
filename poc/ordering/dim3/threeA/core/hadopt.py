import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(20)
for t in range(8):
    Z=np.abs(rng.normal(size=(2,2)))+0.1
    W=Z*(Z.T@Z@Z.T).T; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    f=lambda l:(lambda al:(al.sum(1))@W@((Z**2/al).sum(0)))(Z*np.exp(l.reshape(2,2)))
    r=min((minimize(f,rng.normal(size=4),method='BFGS',options={'gtol':1e-12}) for _ in range(5)),key=lambda r:r.fun)
    L=np.exp(r.x.reshape(2,2))     # alpha/z
    print("rank-1 defect of alpha/z: %.2e   min/T3-1 = %.4f"%(abs(L[0,0]*L[1,1]-L[0,1]*L[1,0])/abs(L[0,0]*L[1,1]),r.fun/T3-1))
