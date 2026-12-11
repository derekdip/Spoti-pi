import sympy as sp, numpy as np, cvxpy as cp, collections, itertools, time, sys
from scipy.optimize import linprog
p,q,r,s,X,Yv=V=sp.symbols('p q r s X Y',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace()
P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
mul={'1':1,'xy':(1+X)*(1+Yv),'z':p+q+r+s,'xy2':(1+X)**2*(1+Yv)**2,'xyz':(1+X)*(1+Yv)*(p+q+r+s),'xy3':(1+X)**3*(1+Yv)**3}[sys.argv[1]]
P=sp.expand(P*mul)
terms={tuple(m):float(c) for m,c in sp.Poly(P,*V).terms()}
E=np.array(list(terms)); target={tuple(2*np.array(k)):v for k,v in terms.items()}
mx=E.max(0); mn=E.min(0); B=[]
for e in itertools.product(*[range(a,b+1) for a,b in zip(mn,mx)]):
    e=np.array(e)
    if linprog(np.zeros(len(E)),A_eq=np.vstack([E.T,np.ones(len(E))]),b_eq=np.concatenate([e,[1]]),bounds=(0,None),method='highs').status==0: B.append(e)
Pf=sp.lambdify(V,P,'numpy'); rng=np.random.default_rng(1); Zs=[]
for _ in range(600):
    b1,b2,a1,a2=rng.uniform(0.2,3,4); Zs.append([b1*a1,b1*a2,b2*a1,b2*a2,b2/b1,a2/a1])
Zs=np.array(Zs); print('max |P| on zero set:',max(abs(Pf(*z)) for z in Zs),flush=True); Xs=np.sqrt(Zs)
cls=collections.defaultdict(list)
for e in B: cls[tuple(e%2)].append(e)
print("terms",len(E),"basis",len(B),"max block",max(len(v) for v in cls.values()),flush=True)
coef=collections.defaultdict(list); blocks=[]
red=0
for c_,mons in cls.items():
    mons=np.array(mons); n=len(mons)
    L=np.array([[1,1,0,0,-1,0],[0,0,1,1,1,0],[1,0,1,0,0,-1],[0,1,0,1,0,1]])  # rows: b1,b2,a1,a2 (x2 scale)
    keyv=[tuple(L@e) for e in mons]; groups=collections.defaultdict(list)
    for i,k in enumerate(keyv): groups[k].append(i)
    Cm=np.zeros((len(groups),n))
    for gi,(k,idx) in enumerate(groups.items()): Cm[gi,idx]=1
    import scipy.linalg as sl
    N=sl.null_space(Cm); red+=N.shape[1]
    if N.shape[1]==0: continue
    R=cp.Variable((N.shape[1],N.shape[1]),symmetric=True); blocks.append(R); Q=N@R@N.T
    for i in range(n):
        for j in range(i,n): coef[tuple(mons[i]+mons[j])].append(Q[i,j]*(1 if i==j else 2))
keys=list(set(coef)|set(target)); rr=cp.Variable(len(keys)); cons=[Q>>0 for Q in blocks]
cons+=[(cp.sum(cp.hstack(coef[k])) if k in coef else 0)-target.get(k,0.0)==rr[i] for i,k in enumerate(keys)]
print("reduced basis",red,flush=True); t=time.time(); pr=cp.Problem(cp.Minimize(cp.norm1(rr)),cons); pr.solve(solver=cp.CLARABEL)
print("mult",sys.argv[1],"scale",sum(abs(v) for v in target.values()),"L1 residual",pr.value,pr.status,"%.0fs"%(time.time()-t))
