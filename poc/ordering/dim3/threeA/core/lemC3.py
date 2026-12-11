import numpy as np
s1,s2=1.0,0.5; S=np.diag([s1,s2])
a,b,m=s1**6,s2**6,s1**2*s2**2*(s1**2+s2**2)
C=np.array([[a,m/2],[m/2,b]])
H=np.array([[1,0.999],[0.999,1]])
w,V=np.linalg.eigh(C*H); v=V[:,0]; print("eig(C∘H)",w)
for t in (1e4,5e4,1e5,1e6):
    X=np.linalg.inv(H)+t*np.outer(v,v); G=S@X@S
    # realize: U from eig of G, Dg; V from eig of H, Dh ; Z=U S V^T
    dg,Ug=np.linalg.eigh(G); dh,Uh=np.linalg.eigh(H)
    U=Ug.T; Vm=Uh.T; Z=U@S@Vm.T
    Dg=U@G@U.T; Dh=Vm@H@Vm.T
    lhs=np.trace(Z@Z.T@Dg@Z@Dh@Z.T); T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    formula=np.trace(X@(C*H))
    print(t,"lhs-T3=%.4g formula-T3=%.4g  offdiag(Dg)=%.1e offdiag(Dh)=%.1e  constraint mineig=%.2e"%(lhs-T3,formula-(a+b),Dg[0,1],Dh[0,1],np.linalg.eigvalsh(Dg-Z@np.linalg.inv(Dh)@Z.T)[0]))
