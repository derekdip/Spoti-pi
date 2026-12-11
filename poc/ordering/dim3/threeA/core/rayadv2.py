import numpy as np, itertools
from scipy.optimize import minimize
E=np.eye(3); Pj=[np.outer(E[x],E[x]) for x in range(3)]
perms=list(itertools.permutations(range(3)))
def coefs(B):
    B2=B@B;B3=B2@B; c=np.zeros((3,3,3))
    for i,j,k in itertools.product(range(3),repeat=3):
        c[i,j,k]=np.trace(Pj[i]@B2@Pj[j]@B@Pj[k]@B3)-np.trace(Pj[i]@B2@Pj[j]@B2@Pj[k]@B2)
    return c
def Bof(x):
    L=np.zeros((3,3));L[np.tril_indices(3)]=x;B=L@L.T;return B/np.trace(B)
def hscore(x):
    c=coefs(Bof(x));H=sum(c.transpose(p) for p in perms).sum(axis=2)
    return np.linalg.eigvalsh(H)[0]/(np.abs(H).max()+1e-300)
TH=np.linspace(0,np.pi/2,121)
def fscore(x):
    c=coefs(Bof(x)); m=np.inf
    sym=sum(c.transpose(p) for p in perms)/6
    for i in range(3):
        o=[y for y in range(3) if y!=i]
        a=np.zeros((len(TH),3));a[:,o[0]]=np.cos(TH);a[:,o[1]]=np.sin(TH)
        g=np.einsum('ijk,ni,nj,nk->n',sym,a,a,a); m=min(m,g.min()/(np.abs(sym).max()+1e-300))
    return m
beta=lambda x:(lambda B:B[0,1]*B[1,2]*B[2,0]/np.trace(B)**3)(Bof(x))
rng=np.random.default_rng(3)
for name,f in [("hessian",hscore),("face",fscore)]:
    for cons in ("any","beta>=0"):
        best=np.inf;bx=None
        for s in range(60):
            x0=rng.normal(size=6)*rng.uniform(0.5,3)
            if cons=="any": obj=f
            else: obj=lambda x: f(x)+1e3*max(0,-beta(x))**1
            r=minimize(obj,x0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-10,'fatol':1e-14})
            v=f(r.x)
            if (cons=="any" or beta(r.x)>=0) and v<best: best=v;bx=r.x
        print(name,cons,"min score %.3e"%best,"beta %.2e"%beta(bx),flush=True)
        print(np.round(Bof(bx),5))
