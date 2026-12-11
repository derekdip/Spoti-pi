# Exact DNN parametrization at d=3: M = S R S, S=diag(exp(s)), R correlation with rho_ij in [0,1], det R >= 0.
import numpy as np, sys
from scipy.optimize import minimize, differential_evolution
rng=np.random.default_rng(int(sys.argv[1]))
def build(s,rho):
    R=np.array([[1,rho[0],rho[1]],[rho[0],1,rho[2]],[rho[1],rho[2],1.]]); S=np.diag(np.exp(s)); return S@R@S, R
def obj(v):
    if np.any(v[[3,4,5,9,10,11]]<0) or np.any(v[[3,4,5,9,10,11]]>1) or np.any(np.abs(v[[0,1,2,6,7,8]])>15): return 100.0
    P,RP=build(v[0:3],v[3:6]); Q,RQ=build(v[6:9],v[9:12])
    dP=np.linalg.det(RP); dQ=np.linalg.det(RQ)
    if dP<0 or dQ<0: return 10+10*(min(dP,0)**2+min(dQ,0)**2)*0+10
    num=np.trace(P@Q@P@P@Q@Q)-np.trace(P@Q@P@Q@P@Q)
    return num/np.trace(P@P@P@Q@Q@Q)
P0,Q0=np.load("rot4_best.npy")
def tov(M):
    s=0.5*np.log(np.diag(M)); R=M/np.sqrt(np.outer(np.diag(M),np.diag(M))); return np.concatenate([s,np.clip([R[0,1],R[0,2],R[1,2]],0,1)])
v0=np.concatenate([tov(P0),tov(Q0)])
print("seed obj",obj(v0))
bounds=[(-15,15)]*3+[(0,1)]*3+[(-15,15)]*3+[(0,1)]*3
best=np.inf
for t in range(int(sys.argv[2])):
    x0=v0+np.concatenate([rng.normal(size=3),rng.normal(size=3)*0.01,rng.normal(size=3),rng.normal(size=3)*0.01]) if t%2==0 else np.array([rng.uniform(a,b) for a,b in bounds])
    x0=np.clip(x0,[b[0] for b in bounds],[b[1] for b in bounds])
    r=minimize(obj,x0,method='L-BFGS-B',bounds=bounds,options={'maxiter':5000})
    r2=minimize(obj,r.x,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-12,'fatol':1e-18})
    f=r2.fun if r2.fun<r.fun else r.fun; x=r2.x if r2.fun<r.fun else r.x
    if f<best:
        best=f; print(t,"best",f,flush=True); np.save("dnnexact_best.npy",x)
#r=differential_evolution(obj,bounds,seed=int(sys.argv[1]),maxiter=3000,popsize=40,tol=1e-14,polish=True)
#print("DE",r.fun)
