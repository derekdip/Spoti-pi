import numpy as np, itertools
from scipy.optimize import minimize
exec(open('svbound.py').read().split('bad=0;n=0')[0])
rng=np.random.default_rng(5)
# (a) near rank-one: Z = beta alpha^T + eps*E
def needgap(Z):
    U,s,Vt=np.linalg.svd(Z); u=np.abs(U[:,0]);v=np.abs(Vt[0]); L0=np.array([np.log(u[1]/u[0]),np.log(v[1]/v[0])])
    w={}
    for c,al in terms(Z): w[tuple(al)]=w.get(tuple(al),0)+c*np.exp(al@L0)
    g=sum(val*np.array(k) for k,val in w.items()); H=np.zeros((2,2))
    for k,val in w.items():
        km=tuple(-np.array(k))
        if k!=(0.0,0.0) and km in w and (k[0]>0 or (k[0]==0 and k[1]>0)): H+=min(val,w[km])*np.outer(k,k)
    return 0.25*g@np.linalg.solve(H,g)/(s[1]**4*(s[0]**2-s[1]**2))
for eps in (1e-1,1e-2,1e-3,1e-4):
    R=[]
    for t in range(300):
        b=rng.uniform(.3,2,2);a=rng.uniform(.3,2,2); E=rng.normal(size=(2,2)); Z=np.outer(b,a)+eps*E
        if Z.min()>0: R.append(needgap(Z))
    print("eps %.0e: max need/gap %.3e"%(eps,max(R)))
# (b) triangular stratum r=0: min of Pt/(XY) - over X,Y, normalized
def Pt_over(l,p,q,s):
    X,Y=np.exp(l); n2=p*p+q*q+s*s; N=2*p**4*q+2*p*p*q**3+3*p*p*q*s*s+2*q**3*s*s+2*q*s**4
    return (n2*s*q*q*X+n2*s*p*q*X/Y+p**3*(p*p+q*q)*Y+p*q*q*n2/Y+s**3*(q*q+s*s)/X-N)
mins=[]
for t in range(3000):
    p,q,s=rng.uniform(0,1,3); m=max(p,q,s); p,q,s=p/m,q/m,s/m
    r=min((minimize(Pt_over,rng.normal(size=2),args=(p,q,s),method='BFGS') for _ in range(3)),key=lambda r:r.fun)
    mins.append((r.fun/(p**5+q**5+s**5),p,q,s))
mins.sort(); print("triangular stratum: smallest normalized min",mins[:3])
