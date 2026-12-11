import numpy as np
rng=np.random.default_rng(30)
st=dict(n=0,idfail=0,bad=0,SH_neg=0,SG_neg=0,Savg_neg=0,mid_needed=0)
worst=[]
for t in range(200000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,3)
    h=np.exp(rng.normal(size=2)*1.5)
    W=Z*(Z@Z.T@Z); K=Z@np.diag(1/h)@Z.T; w=W@h
    # minimal g on hyperbola
    tau=np.sqrt(w[1]/w[0]) if K[0,1]>0 else 1
    g=np.array([K[0,0]+K[0,1]*tau,K[1,1]+K[0,1]/tau])
    LHS=g@W@h; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    U,s,Vt=np.linalg.svd(Z); 
    Gh=U.T@np.diag(g)@U; Hh=Vt@np.diag(h)@Vt.T
    S=np.diag(s); X=np.linalg.inv(S)@Gh@np.linalg.inv(S)
    a,b=s[0]**6,s[1]**6; m=s[0]**2*s[1]**2*(s[0]**2+s[1]**2); C=np.array([[a,m/2],[m/2,b]])
    Cp=np.array([[a,np.sqrt(a*b)],[np.sqrt(a*b),b]]); dl=m/2-np.sqrt(a*b)
    Hi=np.linalg.inv(Hh); Dt=np.linalg.det(Hh)
    t1=(np.sqrt(a)-np.sqrt(b))**2*Hh[0,1]**2/Dt; mid=np.trace((X-Hi)@(Cp*Hh)); t3=2*dl*X[0,1]*Hh[0,1]
    st['n']+=1; tot=LHS-T3
    if abs(tot-(t1+mid+t3))>1e-7*max(1,abs(LHS)): st['idfail']+=1
    if t3<0:
        st['bad']+=1
        if t1+t3<0: st['mid_needed']+=1
print(st)
