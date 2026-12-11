# Move each nonnegative pair to its balanced diagonal gauge (minimizer of convex f), then test simple sufficient conditions.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(3); d=3
def gauge(P,N):
    Z1=N@P@N@P; Z2=P@N; Wt=Z1*Z2.T   # f(x)=sum_ij Wt_ij e^{x_j-x_i}
    f=lambda x: np.sum(Wt*np.exp(x[None,:]-x[:,None]))
    g=lambda x: (Wt*np.exp(x[None,:]-x[:,None])).sum(0)-(Wt*np.exp(x[None,:]-x[:,None])).sum(1)
    r=minimize(f,np.zeros(d),jac=g,method='BFGS',options={'gtol':1e-12})
    Dl=np.diag(np.exp(r.x/2)); return Dl@P@Dl, np.linalg.inv(Dl)@N@np.linalg.inv(Dl)
def conds(P,N):
    C=P@N-N@P; w=np.array([C[2,1],C[0,2],C[1,0]]); x=w/np.linalg.norm(w)
    cov=(P@x)@(N@x)-(x@P@x)*(x@N@x)
    S=(P@N+N@P)/2; lam=np.linalg.eigvalsh(S)
    T=np.linalg.cholesky(P) # Y-basis Laplacian weights: S-I off-diagonals in eigbasis of P^{1/2} N P^{1/2}
    from scipy.linalg import sqrtm
    Ph=np.real(sqrtm(P)); tv,U=np.linalg.eigh(Ph@N@Ph); Pt=U.T@P@U; Sm=Pt*np.linalg.inv(Pt)
    off=Sm-np.diag(np.diag(Sm))
    return cov>=-1e-12, lam[0]+lam[1]>=-1e-12, off.max()<=1e-12, np.allclose(np.diag(P),np.diag(N),rtol=1e-3)
cnt=np.zeros((2,4)); n=0
for t in range(4000):
    X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3)
    P=X@X.T; N=Y@Y.T
    try:
        a=conds(P,N); Pb,Nb=gauge(P,N); b=conds(Pb,Nb)
    except Exception: continue
    cnt[0]+=a; cnt[1]+=b; n+=1
print("fraction satisfying [cov>=0, lam1+lam2>=0, Laplacian weights>=0, equal diagonals]")
print(" original:",np.round(cnt[0]/n,3)); print(" balanced:",np.round(cnt[1]/n,3))
