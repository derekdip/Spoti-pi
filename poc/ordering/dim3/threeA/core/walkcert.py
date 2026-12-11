# Walk-level certificate (all d): for closed walks of length L with x_t = alpha at step t,
#   sym_D_L[ h(x) ] = sum_cuts sum_ab Q_ab f_a(left) f_b(reflected right)  +  P(x),   Q PSD,  P >= 0 on R_+^L
# P certified as nonneg combination of monomials and (x_i-x_j)^2 * monomial.  Vertex cuts need only B>=0 symmetric,
# edge cuts need B PSD.  Feasible => F(l0) >= F(l1) for all A positive diagonal, B PSD entrywise >= 0, any d.
import sympy as sp, itertools, numpy as np, cvxpy as cp, sys
from collections import defaultdict
import scipy.sparse as sps
l0,l1=eval(sys.argv[1]),eval(sys.argv[2]); fdeg=int(sys.argv[3]) if len(sys.argv)>3 else 2
L=sum(l0); X=sp.symbols(f'x0:{L}')
def marks(l): return [0,l[0],l[0]+l[1]]
def sym(expr_fn):
    tot=0
    for s in range(L):
        for refl in (1,-1):
            mp_=lambda t: (refl*t+s)%L
            tot+=expr_fn(mp_)
    return sp.expand(tot)
h=lambda mp_: sp.Mul(*[X[mp_(t)] for t in marks(l0)])-sp.Mul(*[X[mp_(t)] for t in marks(l1)])
H=sym(h)
def todict(e): return {m:float(c) for m,c in sp.Poly(sp.expand(e),*X).terms()} if e!=0 else {}
def monos(vars_,maxdeg):
    out=[sp.Integer(1)]
    for dd in range(1,maxdeg+1):
        for comb in itertools.combinations_with_replacement(vars_,dd): out.append(sp.Mul(*comb))
    return out
cuts=[]
for s in range(L):
    # vertex cut through s and s+L/2 (if L even) ; edge cut between s,s+1 and opposite edge
    if L%2==0:
        left=[(s+t)%L for t in range(L//2+1)]; refl={ (s+t)%L:(s-t)%L for t in range(L//2+1)}
        cuts.append(('V',left,refl))
        left=[(s+1+t)%L for t in range(L//2)]; refl={(s+1+t)%L:(s-t)%L for t in range(L//2)}
        cuts.append(('E',left,refl))
    else:
        left=[(s+t)%L for t in range((L+1)//2)]; refl={(s+t)%L:(s-t)%L for t in range((L+1)//2)}
        cuts.append(('M',left,refl))
keys={}
def K(m):
    if m not in keys: keys[m]=len(keys)
    return keys[m]
Hd=todict(H)
for m in Hd: K(m)
blocks=[]
for typ,left,refl in cuts:
    fs=monos([X[i] for i in left],fdeg)
    fr=[f.subs({X[i]:X[refl[i]] for i in left},simultaneous=True) for f in fs]
    n=len(fs); ent=[]
    for i in range(n):
        for j in range(n):
            for m,c in todict(fs[i]*fr[j]).items(): ent.append((K(m),i*n+j,c))
    blocks.append((n,ent))
# P columns: monomials up to degree D and (x_i-x_j)^2 * monomial
maxd=max(max(sum(m) for m in keys),3)
lin=[]
for dd in range(0,maxd+1):
    for comb in itertools.combinations_with_replacement(range(L),dd): lin.append(todict(sp.Mul(*[X[i] for i in comb])))
for i in range(L):
    for j in range(i+1,L):
        for dd in range(0,maxd-1):
            for comb in itertools.combinations_with_replacement(range(L),dd):
                lin.append(todict((X[i]-X[j])**2*sp.Mul(*[X[k] for k in comb])))
rows=[];cols=[];vals=[]
for j,p in enumerate(lin):
    for m,c in p.items(): rows.append(K(m)); cols.append(j); vals.append(c)
M=len(keys)
c=cp.Variable(len(lin),nonneg=True); expr=sps.csr_matrix((vals,(rows,cols)),shape=(M,len(lin)))@c
for n,ent in blocks:
    Q=cp.Variable((n,n),PSD=True); r,cc,v=zip(*ent)
    expr=expr+sps.csr_matrix((v,(r,cc)),shape=(M,n*n))@cp.vec(Q,order='C')
tgt=np.zeros(M)
for m,cf in Hd.items(): tgt[keys[m]]=cf
s=cp.Variable(M); pr=cp.Problem(cp.Minimize(cp.norm1(s)),[expr+s==tgt]); pr.solve(solver='CLARABEL')
print(l0,">=",l1,"fdeg",fdeg,"cuts",len(cuts),"monomial keys",M,"status",pr.status,"residual",pr.value,"scale",np.abs(tgt).sum())
