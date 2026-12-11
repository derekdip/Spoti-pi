# DNN-pair p=0 unit steps: G(c,0,q) >= G(c,1,q-1), G(x,y,z)=tr(P N^x P N^y P N^z), 0<=c<=q, q>=2. Also verify reduction identity.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(4)
def mp(B,k): return np.linalg.matrix_power(B,k)
def G(P,N,l): return np.trace(P@mp(N,l[0])@P@mp(N,l[1])@P@mp(N,l[2]))
# reduction check
d,m=3,4; M=np.abs(rng.normal(size=(d,m))); A=np.diag(rng.uniform(size=d)); B=M@M.T
print("reduction check", G(A,B,(2,1,3)), G(M.T@A@M, M.T@M,(1,0,2)))
steps=[(c,q) for q in range(2,6) for c in range(0,q+1)]
for d in (3,4):
    for c,q in steps:
        def f(z):
            X=np.exp(z[:d*d].reshape(d,d)); Y=np.exp(z[d*d:].reshape(d,d)); P=X@X.T; N=Y@Y.T
            return np.log(G(P,N,(c,0,q)))-np.log(G(P,N,(c,1,q-1)))
        best=np.inf
        for t in range(60):
            r=minimize(f,rng.normal(size=2*d*d)*rng.uniform(0.5,4),method='L-BFGS-B',options={'maxiter':2000})
            best=min(best,r.fun)
        print(f"d={d} step (c,0,q)=({c},0,{q}) -> ({c},1,{q-1}): min log-ratio {best:.3e}",flush=True)
