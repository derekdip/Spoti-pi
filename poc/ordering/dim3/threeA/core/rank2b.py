import numpy as np
from scipy.optimize import minimize
from mpmath import mp, matrix
mp.dps=50
rng=np.random.default_rng(5)
def PN(x):
    X=np.zeros((3,3));X[:,:2]=x[:6].reshape(3,2);L=np.zeros((3,3));L[np.tril_indices(3)]=x[6:]
    P=X@X.T;N=L@L.T;return P/np.trace(P),N/np.trace(N)
def D(P,N): return np.trace(P@N@P@P@N@N)-np.trace(np.linalg.matrix_power(P@N,3))
def sc(x):
    P,N=PN(x); C=P@N-N@P; return D(P,N)/(np.sum(C*C)+1e-30)
best=np.inf
for s in range(200):
    r=minimize(sc,rng.normal(size=12)*rng.uniform(.5,3),method='Nelder-Mead',options={'maxiter':6000,'fatol':1e-15,'xatol':1e-12})
    if r.fun<best: best=r.fun;bx=r.x
P,N=PN(bx); print("min D/||C||^2 (P rank 2):",best)
Pm,Nm=matrix(P.tolist()),matrix(N.tolist())
tr=lambda M:sum(M[i,i] for i in range(3))
print("50-digit D:",mp.nstr(tr(Pm*Nm*Pm*Pm*Nm*Nm)-tr((Pm*Nm)**3),10),"||C||^2:",mp.nstr(sum(e**2 for e in (Pm*Nm-Nm*Pm)),6))
print(np.round(P,6));print(np.round(N,6))
