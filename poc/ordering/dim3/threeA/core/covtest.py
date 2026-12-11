# d=3: x = unit kernel vector of [P,N].  If <Px,Nx> >= (x'Px)(x'Nx) then D>=0 for any PSD pair (proof: P >= Pxx'P/x'Px).
import numpy as np
rng=np.random.default_rng(21)
def D(P,N): return np.trace(P@N@P@P@N@N)-np.trace(P@N@P@N@P@N)
cnt=0;neg=0;Dneg_given_covneg=0
for t in range(200000):
    X=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,4); Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,4)
    P=X@X.T; N=Y@Y.T; P/=np.trace(P); N/=np.trace(N)
    C=P@N-N@P; w=np.array([C[2,1],C[0,2],C[1,0]]); 
    if np.linalg.norm(w)<1e-12: continue
    x=w/np.linalg.norm(w); cnt+=1
    cov=(P@x)@(N@x)-(x@P@x)*(x@N@x)
    if cov<-1e-14: neg+=1
print("pairs",cnt,"cov<0 fraction",neg/cnt)
