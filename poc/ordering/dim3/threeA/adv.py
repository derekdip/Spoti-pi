"""Constrained adversarial search: minimize log F(c,p,s-p) - log F(c,s//2,s-s//2) over
A=diag(e^a), B=G G^T + eps I subject to B_ij >= 0 (SLSQP).  Covers all doubly nonnegative B."""
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]))
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
def unpack(z,d):
    a=z[:d]; G=z[d:].reshape(d,d); B=G@G.T+1e-6*np.eye(d); B/=np.trace(B)
    return np.diag(np.exp(a-a.max())),B
inst=[(1,0,4),(1,1,4),(2,1,4),(1,1,5),(2,1,5),(3,1,4),(1,0,2),(2,0,4),(3,3,8),(1,1,6),(3,0,4)]
worst={}
for d in (3,4,5):
    for (c,p,s) in inst:
        best=(9,None)
        for r in range(25):
            z0=np.concatenate([rng.normal(0,rng.choice([1,3]),d),np.abs(rng.normal(size=d*d))*np.exp(rng.normal(0,1,d*d))])
            obj=lambda z: np.log(F((c,p,s-p),*unpack(z,d)))-np.log(F((c,s//2,s-s//2),*unpack(z,d)))
            cons={'type':'ineq','fun':lambda z: (lambda B:B[np.triu_indices(d,1)])(unpack(z,d)[1])}
            try:
                res=minimize(obj,z0,method='SLSQP',constraints=[cons],options={'maxiter':500,'ftol':1e-14})
                A,B=unpack(res.x,d)
                if (B>=-1e-12).all() and res.fun<best[0]: best=(res.fun,(np.diag(A).tolist(),B.tolist()))
            except Exception: pass
        worst[(d,c,p,s)]=best
        print(d,(c,p,s),f"min log ratio {best[0]:.3e}",flush=True)
neg=[(k,v[0]) for k,v in worst.items() if v[0]<-1e-9]
print("NEGATIVE:",neg)
if neg:
    k=min(neg,key=lambda x:x[1])[0]; print("worst witness",k,worst[k][1])
