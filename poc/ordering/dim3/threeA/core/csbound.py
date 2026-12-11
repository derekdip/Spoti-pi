import numpy as np
rng=np.random.default_rng(18); worst=np.inf; neg=0; N=400000
for t in range(N):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.2,4)
    if t%5==0: Z[rng.integers(2),rng.integers(2)]=0
    W=Z*(Z.T@Z@Z.T).T; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    L=2*(np.sqrt(W[0,0]*W[1,1])+np.sqrt(W[0,1]*W[1,0]))*(np.sqrt(Z[0,0]*Z[1,1])+np.sqrt(Z[0,1]*Z[1,0]))**2
    r=L/T3-1; worst=min(worst,r); neg+=r<-1e-12
print("CS bound: min (L/T3 - 1) =",worst," violations:",neg,"/",N)
