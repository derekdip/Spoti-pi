import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.special import logsumexp
rng=np.random.default_rng(3); d=3
def gauge(P,N):
    from scipy.optimize import minimize
    Wt=(N@P@N@P)*(P@N).T; L=np.log(Wt)
    def fg(x):
        E=L+x[None,:]-x[:,None]; m=E.max(); w=np.exp(E-m); f=w.sum()
        return m+np.log(f), (w.sum(0)-w.sum(1))/f
    r=minimize(fg,np.zeros(d),jac=True,method='BFGS',options={'gtol':1e-14,'maxiter':10000})
    x=r.x; g=fg(x)[1]
    Dl=np.diag(np.exp(x/2)); Di=np.diag(np.exp(-x/2))
    return Dl@P@Dl, Di@N@Di, np.abs(g).max()
def conds(P,N):
    C=P@N-N@P; w=np.array([C[2,1],C[0,2],C[1,0]]); x=w/np.linalg.norm(w)
    cov=((P@x)@(N@x)-(x@P@x)*(x@N@x))/np.trace(P@N)
    S=(P@N+N@P)/2; lam=np.linalg.eigvalsh(S)/np.trace(P@N)
    return cov, lam[0]+lam[1]
bad=[];n=0
for t in range(20000):
    X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3)
    P=X@X.T; N=Y@Y.T; P/=np.trace(P); N/=np.trace(N)
    Pb,Nb,gres=gauge(P,N)
    if gres>1e-9: continue
    n+=1; c,l=conds(Pb,Nb)
    if c<-1e-10 or l<-1e-10: bad.append((c,l,P,N))
print("converged",n,"failures (cov<0 or lam1+lam2<0):",len(bad))
print("cov<0:",sum(b[0]<-1e-10 for b in bad),"lam<0:",sum(b[1]<-1e-10 for b in bad))
if bad: print("worst",min(b[0] for b in bad),min(b[1] for b in bad))
import pickle; pickle.dump(bad[:50],open('balanced_bad.pkl','wb'))
