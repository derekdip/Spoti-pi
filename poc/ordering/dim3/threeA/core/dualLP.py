import numpy as np
from scipy.optimize import linprog, minimize
rng=np.random.default_rng(31)
th=np.linspace(0,np.pi,181)[:-1]; dirs=np.stack([np.cos(th),np.sin(th)],1)
S=np.repeat(dirs,len(dirs),0); T=np.tile(dirs,(len(dirs),1))
A=np.einsum('ki,kj->kij',S**2,T**2).reshape(len(S),4)
def primal(Z):
    W=Z*(Z@Z.T@Z)
    def f(l):
        h=np.exp(l); K=Z@np.diag(1/h)@Z.T; w=W@h; om=np.sqrt(w); return om@K@om
    return min(minimize(f,rng.normal(size=2),method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-15}).fun for _ in range(3))
gaps=[]
for t in range(300):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,3); Z/=np.linalg.norm(Z)
    W=Z*(Z@Z.T@Z); T3=np.trace(np.linalg.matrix_power(Z@Z.T,3))
    c=np.einsum('ki,ij,kj->k',S,Z,T)**2
    r=linprog(-c,A_ub=A.T,b_ub=W.ravel(),bounds=(0,None),method='highs')
    dual=-r.fun; P=primal(Z)
    gaps.append((dual/T3-1,P/T3-1,(P-dual)/T3))
g=np.array(gaps)
print("dual/T3-1: min %.3e | primal/T3-1 min %.3e | primal-dual gap/T3 max %.3e"%(g[:,0].min(),g[:,1].min(),g[:,2].max()))
print("fraction where dual >= T3:",(g[:,0]>=-1e-9).mean())
