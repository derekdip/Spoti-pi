import sympy as sp, numpy as np, cvxpy as cp, time, collections, itertools, sys
from scipy.optimize import linprog
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
mult={'a':a11+a12+a21+a22,'ab':(a11+a12+a21+a22)*(b11+b12+b21+b22)}[sys.argv[1]]
F=sp.expand(D*mult)
terms={tuple(m):float(c) for m,c in sp.Poly(F,*V).terms()}
E=np.array(list(terms.keys())); target={tuple(2*k):v for k,v in zip(map(np.array,terms.keys()),terms.values())}
target={tuple(2*np.array(k)):v for k,v in terms.items()}
da,db=E[0,:4].sum(),E[0,4:].sum(); mx=E.max(0); B=[]
for e in itertools.product(*[range(m+1) for m in mx]):
    e=np.array(e)
    if e[:4].sum()!=da or e[4:].sum()!=db: continue
    r=linprog(np.zeros(len(E)),A_eq=np.vstack([E.T,np.ones(len(E))]),b_eq=np.concatenate([e,[1]]),bounds=(0,None),method='highs')
    if r.status==0: B.append(e)
print("terms",len(E),"basis",len(B),flush=True)
cls=collections.defaultdict(list)
for e in B: cls[tuple(e%2)].append(e)
print("max block",max(len(v) for v in cls.values()),flush=True)
coef=collections.defaultdict(list); blocks=[]
for c,mons in cls.items():
    n=len(mons); Q=cp.Variable((n,n),symmetric=True); blocks.append(Q)
    for i in range(n):
        for j in range(i,n): coef[tuple(mons[i]+mons[j])].append(Q[i,j]*(1 if i==j else 2))
keys=list(set(coef)|set(target)); r=cp.Variable(len(keys)); cons=[Q>>0 for Q in blocks]
assert all(k in coef for k in target)
cons+=[cp.sum(cp.hstack(coef[k]))-target.get(k,0.0)==r[i] for i,k in enumerate(keys)]
t=time.time(); pr=cp.Problem(cp.Minimize(cp.norm1(r)),cons); pr.solve(solver=cp.CLARABEL)
print("mult",sys.argv[1],"scale",sum(abs(v) for v in target.values()),"L1 residual",pr.value,pr.status,"%.0fs"%(time.time()-t))
