import sympy as sp, numpy as np, cvxpy as cp, time, collections, itertools, sys
from scipy.optimize import linprog, least_squares
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
mult={'1':sp.Integer(1),'a':a11+a12+a21+a22}[sys.argv[1]]
F=sp.expand(D*mult)
terms={tuple(m):float(c) for m,c in sp.Poly(F,*V).terms()}
E=np.array(list(terms.keys())); target={tuple(2*np.array(k)):v for k,v in terms.items()}
Df=sp.lambdify(V,D,'numpy')
# zero points
rng=np.random.default_rng(0); Zs=[]
for _ in range(400):
    p,q,u,w=rng.uniform(0.2,3,4)
    Zs.append([p,q,p,q,u,u,w,w])
Zs=np.array(Zs); print("max |D| at sampled zeros:",max(abs(Df(*z)) for z in Zs),flush=True)
X=np.sqrt(Zs)   # x = sqrt(a), y = sqrt(b)
da,db=E[0,:4].sum(),E[0,4:].sum(); mx=E.max(0); B=[]
for e in itertools.product(*[range(m+1) for m in mx]):
    e=np.array(e)
    if e[:4].sum()!=da or e[4:].sum()!=db: continue
    if linprog(np.zeros(len(E)),A_eq=np.vstack([E.T,np.ones(len(E))]),b_eq=np.concatenate([e,[1]]),bounds=(0,None),method='highs').status==0: B.append(e)
cls=collections.defaultdict(list)
for e in B: cls[tuple(e%2)].append(e)
coef=collections.defaultdict(list); blocks=[]; red=0; tot=0
for c,mons in cls.items():
    mons=np.array(mons); Mv=np.prod(X[:,None,:]**mons[None,:,:],axis=2).T   # n x K
    U,s,_=np.linalg.svd(Mv,full_matrices=True); rk=(s>1e-9*s[0]).sum(); N=U[:,rk:]   # complement
    n=len(mons); tot+=n; red+=N.shape[1]
    if N.shape[1]==0: continue
    R=cp.Variable((N.shape[1],N.shape[1]),symmetric=True); blocks.append(R); Q=N@R@N.T
    for i in range(n):
        for j in range(i,n): coef[tuple(mons[i]+mons[j])].append(Q[i,j]*(1 if i==j else 2))
print("basis",tot,"-> reduced",red,flush=True)
keys=list(set(coef)|set(target)); missing=[k for k in target if k not in coef]
print("target monomials lost:",len(missing))
r=cp.Variable(len(keys)); cons=[R>>0 for R in blocks]
cons+=[(cp.sum(cp.hstack(coef[k])) if k in coef else 0)-target.get(k,0.0)==r[i] for i,k in enumerate(keys)]
t=time.time(); pr=cp.Problem(cp.Minimize(cp.norm1(r)),cons); pr.solve(solver=cp.CLARABEL)
print("mult",sys.argv[1],"facially reduced L1 residual",pr.value,pr.status,"%.0fs"%(time.time()-t))
