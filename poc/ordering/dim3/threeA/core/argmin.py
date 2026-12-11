import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def Phi(l,Z):
    om=np.array([1,np.exp(l[0])]);ps=np.array([1,np.exp(l[1])])
    W=Z*(Z@Z.T@Z); return np.sum(W*np.outer((Z@ps)/om,(Z.T@om)/ps))
res=[]
for t in range(2000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,2)
    T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    r=min((minimize(Phi,rng.normal(size=2),args=(Z,),method='BFGS',options={'gtol':1e-12}) for _ in range(3)),key=lambda r:r.fun)
    U,s,Vt=np.linalg.svd(Z); u=np.abs(U[:,0]); v=np.abs(Vt[0])
    lsv=[np.log(u[1]/u[0]),np.log(v[1]/v[0])]
    p,q,rr,ss=Z.ravel(); lgm=[0.5*np.log(rr*ss/(p*q)),0.5*np.log(q*ss/(p*rr))]
    res.append([np.abs(r.x-lsv).max(),np.abs(r.x-lgm).max(),(Phi(lsv,Z)-r.fun)/T3,(Phi(lgm,Z)-r.fun)/T3,r.fun/T3-1])
R=np.array(res)
print("median |argmin - SV point| (log):",np.median(R[:,0])," geo-mean point:",np.median(R[:,1]))
print("median excess at SV point /T3:",np.median(R[:,2])," at geo point:",np.median(R[:,3]))
print("Phi at geo point >= T3 always?",(np.array([1])) , "min (Phi_geo-T3)/T3:", (R[:,3]+R[:,4]).min(), " SV:",(R[:,2]+R[:,4]).min())
