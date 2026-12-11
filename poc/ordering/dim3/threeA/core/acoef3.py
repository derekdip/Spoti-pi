import numpy as np, itertools
rng=np.random.default_rng(12)
def G(a,B):
    A=np.diag(a); B2=B@B; B3=B2@B
    return np.trace(A@B2@A@B@A@B3)-np.trace(np.linalg.matrix_power(A@B2,3))
def coefs(B):
    # exact: G(a)=sum c_al a^al ; extract via finite differences on symbolic structure
    E=np.eye(3); c={}
    for i in range(3):
        for j in range(3):
            for k in range(3):
                Ai,Aj,Ak=[np.outer(E[x],E[x]) for x in (i,j,k)]
                B2=B@B;B3=B2@B
                v=np.trace(Ai@B2@Aj@B@Ak@B3)-np.trace(Ai@B2@Aj@B2@Ak@B2)
                al=tuple(np.bincount([i,j,k],minlength=3)); c[al]=c.get(al,0)+v
    return c
neg={};n=0
for t in range(50000):
    X=rng.normal(size=(3,3))*rng.uniform(0.1,1,(3,3)); B=X@X.T
    if B[0,1]*B[1,2]*B[2,0]<0: continue
    n+=1
    for al,v in coefs(B).items():
        if v<-1e-12*np.trace(B)**6: neg[al]=neg.get(al,0)+1
print(n,neg)
