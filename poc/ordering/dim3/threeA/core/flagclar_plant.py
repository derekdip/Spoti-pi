# Same certificate as flagsdp.py (G1,G2,LP) but built directly for Clarabel (feasibility; infeasibility certificate if none).
import itertools, numpy as np, scipy.sparse as sps, sympy as sp, sys, clarabel, pickle
use=set(sys.argv[1].split(','))
pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def vP(i,j): return pairs.index((min(i,j),max(i,j)))
def vN(i,j): return 6+vP(i,j)
def mono(*vs):
    e=[0]*12
    for v in vs: e[v]+=1
    return tuple(e)
def add(*es): return tuple(sum(x) for x in zip(*es))
pv=sp.symbols('p11 p22 p33 p12 p13 p23'); nv=sp.symbols('n11 n22 n33 n12 n13 n23')
def mat(v): return sp.Matrix([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
P=mat(pv); N=mat(nv); allv=list(pv)+list(nv)
PD0=sp.Poly(sp.expand((P*N*P*P*N*N).trace()-(P*N*P*N*P*N).trace()),*allv).as_dict()
_rng=np.random.default_rng(1)
def _plant():
    from collections import defaultdict
    out=defaultdict(float)
    bil_=[tuple(1 if t in (c,6+e) else 0 for t in range(12)) for c in range(6) for e in range(6)]
    pairs_=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    vP_=lambda i,j: pairs_.index((min(i,j),max(i,j)))
    idx=[(i,m) for i in range(3) for m in bil_]
    G=_rng.normal(size=(len(idx),4)); Q=G@G.T
    for x in range(len(idx)):
        for y in range(len(idx)):
            e=[a+b for a,b in zip(idx[x][1],idx[y][1])]; e[vP_(idx[x][0],idx[y][0])]+=1; e[6+3]+=1
            out[tuple(e)]+=Q[x,y]
    return dict(out)
PD=_plant()
keys={}
def K(t):
    if t not in keys: keys[t]=len(keys)
    return keys[t]
for t in PD: K(t)
bil=[mono(c,6+e) for c in range(6) for e in range(6)]
cols_r=[];cols_c=[];cols_v=[]; ncol=0; cones=[]; psd_sizes=[]
def add_psd(index, wfn):
    global ncol
    n=len(index); start=ncol
    # svec upper-triangular column-wise: for j in range(n): for i in range(j+1)
    k=0
    for j in range(n):
        for i in range(j+1):
            if i==j:
                w=wfn(index[i],index[i]); cols_r.append(K(w)); cols_c.append(start+k); cols_v.append(1.0)
            else:
                w=wfn(index[i],index[j]); cols_r.append(K(w)); cols_c.append(start+k); cols_v.append(2.0/np.sqrt(2))
            k+=1
    ncol+=k; psd_sizes.append((start,n))
# ---- pruning ----
blockdefs=[]
if "G1" in use:
    for ab in range(6): blockdefs.append(([(i,m) for i in range(3) for m in bil], (lambda X,Y,ab=ab: add(X[1],Y[1],mono(vP(X[0],Y[0]),6+ab)))))
if "G2" in use:
    for ab in range(6): blockdefs.append(([(i,m) for i in range(3) for m in bil], (lambda X,Y,ab=ab: add(X[1],Y[1],mono(vN(X[0],Y[0]),ab)))))
if "G3" in use:
    blockdefs.append(([(i,k,m) for i in range(3) for k in range(3) for m in bil], (lambda X,Y: add(X[2],Y[2],mono(vP(X[0],Y[0]),vN(X[1],Y[1]))))))
def lpcols():
    out=[]
    if "LP" not in use: return out
    def pol(e): return sp.Poly(sp.expand(e),*allv).as_dict()
    gens=[({mono():1},(0,0))]
    for M,o in ((P,0),(N,1)):
        for i,j in itertools.combinations(range(3),2): gens.append((pol(M[i,i]*M[j,j]-M[i,j]**2),(2,0) if o==0 else (0,2)))
        gens.append((pol(M.det()),(3,0) if o==0 else (0,3)))
    for g,(gp,gn) in gens:
        for cp_ in itertools.combinations_with_replacement(range(6),3-gp):
            for cn in itertools.combinations_with_replacement(range(6),3-gn):
                mo=mono(*cp_,*[6+c for c in cn]); out.append({add(e,mo):float(c) for e,c in g.items()})
    return out
LPC=lpcols()
alive=[list(range(len(ix))) for ix,_ in blockdefs]; lpalive=set(range(len(LPC)))
supp=set(PD)
changed=True
while changed:
    changed=False
    # for each monomial: is there any "free-sign" contribution? (offdiag gram entry, or LP column with negative coef)
    free=set(); posonly={}
    for bi,(ix,w) in enumerate(blockdefs):
        al=alive[bi]
        for a in range(len(al)):
            for c in range(a,len(al)):
                t=w(ix[al[a]],ix[al[c]])
                if a==c: posonly.setdefault(t,[]).append(('g',bi,al[a]))
                else: free.add(t)
    for j in lpalive:
        for t,cf in LPC[j].items():
            if cf<0: free.add(t)
            else: posonly.setdefault(t,[]).append(('l',j))
    for t,lst in posonly.items():
        if t in supp or t in free: continue
        for it in lst:
            if it[0]=='g':
                if it[2] in alive[it[1]]: alive[it[1]].remove(it[2]); changed=True
            else:
                if it[1] in lpalive: lpalive.discard(it[1]); changed=True
print("pruned block sizes",[len(a) for a in alive],"lp cols",len(lpalive),flush=True)
for bi,(ix,w) in enumerate(blockdefs):
    if alive[bi]: add_psd([ix[k] for k in alive[bi]], w)
lp_start=ncol
for j in sorted(lpalive):
    for t,cf in LPC[j].items(): cols_r.append(K(t)); cols_c.append(ncol); cols_v.append(cf)
    ncol+=1
use_lp_done=True
if False:
    for ab in range(6): add_psd([(i,m) for i in range(3) for m in bil], lambda X,Y,ab=ab: add(X[1],Y[1],mono(vP(X[0],Y[0]),6+ab)))
if False:
    for ab in range(6): add_psd([(i,m) for i in range(3) for m in bil], lambda X,Y,ab=ab: add(X[1],Y[1],mono(vN(X[0],Y[0]),ab)))
if False:
    add_psd([(i,k,m) for i in range(3) for k in range(3) for m in bil], lambda X,Y: add(X[2],Y[2],mono(vP(X[0],Y[0]),vN(X[1],Y[1]))))
if False:
    def pol(e): return sp.Poly(sp.expand(e),*allv).as_dict()
    gens=[({mono():1},(0,0))]
    for M,o in ((P,0),(N,1)):
        for i,j in itertools.combinations(range(3),2): gens.append((pol(M[i,i]*M[j,j]-M[i,j]**2),(2,0) if o==0 else (0,2)))
        gens.append((pol(M.det()),(3,0) if o==0 else (0,3)))
    for g,(gp,gn) in gens:
        for cp_ in itertools.combinations_with_replacement(range(6),3-gp):
            for cn in itertools.combinations_with_replacement(range(6),3-gn):
                mo=mono(*cp_,*[6+c for c in cn])
                for e,c in g.items(): cols_r.append(K(add(e,mo))); cols_c.append(ncol); cols_v.append(float(c))
                ncol+=1
nlp=ncol-lp_start
M_=len(keys)
Aeq=sps.csr_matrix((cols_v,(cols_r,cols_c)),shape=(M_,ncol))
b_eq=np.zeros(M_)
for t,c in PD.items(): b_eq[keys[t]]=float(c)
# constraints: Aeq x = b (zero cone); -x_psd in PSD (s = x); -x_lp in nonneg
I=sps.identity(ncol,format='csc')
A=sps.vstack([Aeq,-I]).tocsc(); b=np.concatenate([b_eq,np.zeros(ncol)])
cl=[clarabel.ZeroConeT(M_)]
for start,n in psd_sizes: cl.append(clarabel.PSDTriangleConeT(n))
if nlp: cl.append(clarabel.NonnegativeConeT(nlp))
print("vars",ncol,"eq",M_,"psd",[n for _,n in psd_sizes],flush=True)
Pm=sps.csc_matrix((ncol,ncol)); q=np.zeros(ncol)
st=clarabel.DefaultSettings(); st.verbose=False; st.max_iter=400
sol=clarabel.DefaultSolver(Pm,q,A,b,cl,st).solve()
print(use,"status",sol.status,"iters",sol.iterations,flush=True)
x=np.array(sol.x); print("eq residual",np.abs(Aeq@x-b_eq).max())
eigmin=[]
for start,n in psd_sizes:
    Q=np.zeros((n,n)); k=0
    for j in range(n):
        for i in range(j+1):
            Q[i,j]=Q[j,i]=x[start+k]/(1 if i==j else np.sqrt(2)); k+=1
    eigmin.append(np.linalg.eigvalsh(Q)[0])
print("min eig per block",np.round(eigmin,10)); print("min lp",x[lp_start:].min() if nlp else None)
pickle.dump({'x':x,'keys':keys,'psd':psd_sizes,'lp_start':lp_start},open('flagclar_%s.pkl'%'_'.join(sorted(use)),'wb'))
