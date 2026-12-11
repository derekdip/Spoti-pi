import numpy as np
rng=np.random.default_rng(16); e=0; neg=0; Rneg=0
for t in range(100000):
    g=np.exp(rng.normal(size=2));h=np.exp(rng.normal(size=2));Z=np.abs(rng.normal(size=(2,2)));Z/=np.linalg.norm(Z,2)*rng.uniform(1,2)
    Dg,Dh=np.diag(g),np.diag(h);W=Z@Dh@Z.T;W2=Z@Dh@Dh@Z.T;R=W2-W@W
    D=np.trace(Dg@W@Dg@Dg@W2)-np.trace(np.linalg.matrix_power(Dg@W,3))
    D0=(g[0]-g[1])**2*W[0,1]**2*(g[0]*W[0,0]+g[1]*W[1,1])
    T=g[0]**3*W[0,0]*R[0,0]+g[1]**3*W[1,1]*R[1,1]+g[0]*g[1]*(g[0]+g[1])*W[0,1]*R[0,1]
    e=max(e,abs(D-D0-T)/abs(D).clip(1e-12)); neg+=D<-1e-12; Rneg+=R[0,1]<0
print("identity rel err",e," D<0:",neg," R12<0:",Rneg)
