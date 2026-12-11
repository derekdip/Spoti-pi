import sympy as sp, numpy as np, cvxpy as cp, itertools, time, sys
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
b1,b2,a1,a2=sp.symbols('b1 b2 a1 a2',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace(); P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
# space of f = sum c * Zk * {1,X,Y,XY} vanishing on zero set
cand=[sp.Mul(*zz)*m for zz in itertools.combinations_with_replacement((p,q,r,s),2) for m in (1,X,Yv,X*Yv)]
sub={p:b1*a1,q:b1*a2,r:b2*a1,s:b2*a2,X:b2/b1,Yv:a2/a1}
c=sp.symbols('c0:%d'%len(cand)); f=sum(ci*mi for ci,mi in zip(c,cand))
ex=sp.expand(sp.together(f.subs(sub)).as_numer_denom()[0])
eqs=sp.Poly(ex,b1,b2,a1,a2).coeffs()
M=sp.Matrix([[sp.diff(e,ci) for ci in c] for e in eqs]); N=M.nullspace()
basis=[sp.expand(sum(v[i]*cand[i] for i in range(len(cand)))) for v in N]
print("vanishing quadratic forms:",len(basis))
mus=[sp.Mul(*t) for t in itertools.combinations_with_replacement((p,q,r,s),2)]
mode=sys.argv[1] if len(sys.argv)>1 else 'z4'
xy=[X**i*Yv**j for i in range(3) for j in range(3)]
mus=[m*x for m in mus for x in xy]
gens=sp.symbols('p q r s X Y')
def poly(e): return sp.Poly(e,p,q,r,s,X,Yv).as_dict()
# products
nb=len(basis); prod={}
for i in range(nb):
    for j in range(i,nb): prod[(i,j)]=sp.expand(basis[i]*basis[j])
Pd=poly(P); coef={}; Qs=[]
t0=time.time()
dX=[sp.degree(f,X) for f in basis]; dY=[sp.degree(f,Yv) for f in basis]
for mu in mus:
    mx,my=sp.degree(mu,X),sp.degree(mu,Yv)
    sel=[i for i in range(nb) if mx+2*dX[i]<=2 and my+2*dY[i]<=2]
    if not sel: continue
    Q=cp.Variable((len(sel),len(sel)),symmetric=True); Qs.append(Q)
    for a_,i in enumerate(sel):
      for b_,j in enumerate(sel):
        if j<i: continue
        e=prod[(i,j)]
        for mon,cf in poly(mu*e).items():
            coef.setdefault(mon,[]).append(float(cf)*(1 if i==j else 2)*Q[a_,b_])
keys=set(coef)|set(Pd); rr=cp.Variable(len(keys))
cons=[Q>>0 for Q in Qs]+[ (cp.sum(cp.hstack(coef[k])) if k in coef else 0)-float(Pd.get(k,0))==rr[n] for n,k in enumerate(keys)]
print("blocks",len(Qs),"monomials",len(keys),"build %.0fs"%(time.time()-t0),flush=True)
pr=cp.Problem(cp.Minimize(cp.norm1(rr)),cons); pr.solve(solver=cp.CLARABEL)
print(mode,"L1 residual",pr.value,pr.status,"scale",sum(abs(float(v)) for v in Pd.values()))
