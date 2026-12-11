import numpy as np
rng=np.random.default_rng(1); neg_eig=0; nonneg=0; worst=0; W=None
for t in range(400000):
    Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,3)
    if t%3==0: Y[rng.integers(3),rng.integers(3)]=0
    if t%5==0: np.fill_diagonal(Y,np.diag(Y)*rng.uniform(0,1,3)**4)
    ev=np.linalg.eigvals(Y); gap=np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y)
    if np.abs(ev.imag).max()>1e-10*np.abs(ev).max() or gap>=0: continue
    if ev.real.min()< -1e-12*np.abs(ev).max(): neg_eig+=1
    else:
        nonneg+=1; r=gap/np.abs(Y).max()**3
        if r<worst: worst=r; W=Y.copy()
print("real spectrum & gap<0: with a negative eigenvalue",neg_eig,"| all eigenvalues >=0:",nonneg,"worst",worst)
if W is not None: np.set_printoptions(precision=6); print(W/np.abs(W).max()); print(np.linalg.eigvals(W)/np.abs(W).max())
