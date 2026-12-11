import numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def gauge(P,N,d):
    L=np.log((N@P@N@P)*(P@N).T)
    def fg(x):
        E=L+x[None,:]-x[:,None]; m=E.max(); w=np.exp(E-m); f=w.sum(); return m+np.log(f),(w.sum(0)-w.sum(1))/f
    r=minimize(fg,np.zeros(d),jac=True,method='BFGS',options={'gtol':1e-14,'maxiter':10000})
    g=fg(r.x)[1]; Dl=np.diag(np.exp(r.x/2)); Di=np.diag(np.exp(-r.x/2)); return Dl@P@Dl,Di@N@Di,np.abs(g).max()
for d in (3,4,5,6):
    n=0; ok0=0; okb=0; Dneg=0
    for t in range(4000):
        X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3)
        P=X@X.T; N=Y@Y.T; P/=np.trace(P); N/=np.trace(N)
        Pb,Nb,g=gauge(P,N,d)
        if g>1e-9: continue
        n+=1
        for (A,B),k in (((P,N),0),((Pb,Nb),1)):
            lam=np.linalg.eigvalsh((A@B+B@A)/2)/np.trace(A@B)
            if lam[0]+lam[1]>=-1e-10:
                if k==0: ok0+=1
                else: okb+=1
    print(f"d={d}: lam1+lam2>=0  original {ok0/n:.3f}   balanced {okb/n:.4f}   (n={n})",flush=True)
