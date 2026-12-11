import numpy as np
rng=np.random.default_rng(11)
def G(a,B):
    A=np.diag(a); B2=B@B; B3=B2@B
    return np.trace(A@B2@A@B@A@B3)-np.trace(np.linalg.matrix_power(A@B2,3))
cnt=dict(psi_neg=0,phi_neg=0,G_neg=0,n=0,flipPSD=0); worst=1
for t in range(200000):
    X=rng.normal(size=(3,3))*rng.uniform(0.1,1,(3,3)); B=X@X.T
    if t%2: B+=np.diag(rng.uniform(0,1,3))*0
    s=np.sign(B[0,1]*B[1,2]*B[2,0])
    if s<0: B[0,1]*=-1;B[1,0]*=-1        # make beta>=0 (B stays PSD? no -> recheck)
    if np.linalg.eigvalsh(B).min()<0: continue
    a=np.exp(rng.normal(size=3)*rng.uniform(0,3))
    Bf=B.copy(); Bf[0,1]*=-1;Bf[1,0]*=-1
    g1,g2=G(a,B),G(a,Bf); phi=(g1+g2)/2; bpsi=(g1-g2)/2
    sc=(a.sum()*np.trace(B))**3*np.trace(B)**3
    cnt['n']+=1; cnt['psi_neg']+=bpsi<-1e-12*sc; cnt['phi_neg']+=phi<-1e-12*sc; cnt['G_neg']+=g1<-1e-12*sc
    cnt['flipPSD']+=np.linalg.eigvalsh(Bf).min()>=0
print(cnt)
