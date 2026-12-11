import numpy as np, sys
from scipy.optimize import minimize
from scipy.linalg import expm
rng=np.random.default_rng(int(sys.argv[1])); d=3; k=6
def sym(x):
    S=np.zeros((d,d)); S[np.triu_indices(d)]=x; return S+S.T-np.diag(np.diag(S))
def skew(x):
    S=np.zeros((d,d)); S[np.triu_indices(d,1)]=x; return S-S.T
def ratio(P,Q): return np.trace(P@Q@P@P@Q@Q)/np.trace(P@Q@P@Q@P@Q)-1
def hj(z):
    P=expm(sym(z[:k])); Q=expm(sym(z[k:])); return np.trace(P@Q@P@P@Q@Q)/np.trace(P@P@P@Q@Q@Q)
def neg(M):
    dg=np.sqrt(np.outer(np.diag(M),np.diag(M))); return np.sum(np.minimum(M/dg,0)**2)/2
viol=[]
for t in range(600):
    r=minimize(hj,rng.normal(size=2*k)*rng.uniform(1,5),method='L-BFGS-B',options={'maxiter':2000})
    P=expm(sym(r.x[:k])); Q=expm(sym(r.x[k:]))
    if ratio(P,Q)<0: viol.append(r.x)
print("violators found",len(viol),flush=True)
best=np.inf
for z0 in viol:
    # phase 2: minimize neg mass over (P,Q,R) keeping ratio<0 (barrier)
    def obj(z):
        P=expm(sym(z[:k])); Q=expm(sym(z[k:2*k])); R=expm(skew(z[2*k:])); P=R@P@R.T; Q=R@Q@R.T
        r=ratio(P,Q)
        return neg(P)+neg(Q)+ (1e3*(r+1e-6)**2 if r>-1e-6 else 0)
    for s in range(5):
        z=np.concatenate([z0,rng.normal(size=3)*2])
        r=minimize(obj,z,method='Nelder-Mead',options={'maxiter':20000,'maxfev':20000,'xatol':1e-10,'fatol':1e-14})
        r=minimize(obj,r.x,method='L-BFGS-B')
        if r.fun<best:
            best=r.fun; z=r.x; P=expm(sym(z[:k])); Q=expm(sym(z[k:2*k])); R=expm(skew(z[2*k:])); P=R@P@R.T; Q=R@Q@R.T
            np.save("rot4_best.npy",np.array([P,Q])); print("  corr P",np.round(P/np.sqrt(np.outer(np.diag(P),np.diag(P))),6).tolist(),"\n  corr Q",np.round(Q/np.sqrt(np.outer(np.diag(Q),np.diag(Q))),6).tolist()); print(f"best negmass {best:.3e} ratio {ratio(P,Q):.3e} negP {neg(P):.2e} negQ {neg(Q):.2e}",flush=True)
