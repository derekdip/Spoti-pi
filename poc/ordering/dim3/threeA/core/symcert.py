# Symmetry-reduced (S3 x swap) matrix-weighted SOS certificate for  D * mult  >= 0  on 3x3 nonnegative pairs.
# usage: symcert.py <mult: 1|trace> <families comma list: W (weighted G1/G2), S (plain SOS with monomial mult), T (P(x)N weighted), LP>
import itertools, numpy as np, scipy.sparse as sps, sympy as sp, sys, clarabel, pickle, time
multname=sys.argv[1]; use=set(sys.argv[2].split(','))
T0=time.time()
pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def vP(i,j): return pairs.index((min(i,j),max(i,j)))
def vN(i,j): return 6+vP(i,j)
# group action on variable indices
perms=list(itertools.permutations(range(3)))
def act_var(g):
    pi,sw=g; out=[0]*12
    for k,(i,j) in enumerate(pairs):
        a=vP(pi[i],pi[j]); out[k]=a+6 if sw else a; out[6+k]=a if sw else a+6
    return out
G=[(pi,sw) for pi in perms for sw in (0,1)]
ACT=[act_var(g) for g in G]
def gact(t,A):
    e=[0]*12
    for k,v in enumerate(t):
        if v: e[A[k]]+=v
    return tuple(e)
def canon(t): return min(gact(t,A) for A in ACT)
def mono(*vs):
    e=[0]*12
    for v in vs: e[v]+=1
    return tuple(e)
def add(*es): return tuple(sum(x) for x in zip(*es))
pv=sp.symbols('p11 p22 p33 p12 p13 p23'); nv=sp.symbols('n11 n22 n33 n12 n13 n23')
def mat(v): return sp.Matrix([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
P=mat(pv); N=mat(nv); allv=list(pv)+list(nv)
Dexpr=(P*N*P*P*N*N).trace()-(P*N*P*N*P*N).trace()
if multname=="trace": Dexpr=Dexpr*(P.trace()+N.trace())
PD=sp.Poly(sp.expand(Dexpr),*allv).as_dict()
PLANT=len(sys.argv)>3 and sys.argv[3]=='plant'

deg=sum(next(iter(PD)))
bideg=set((sum(t[:6]),sum(t[6:])) for t in PD)
print("target degree",deg,"bidegrees",bideg,"terms",len(PD),flush=True)
def monos_bideg(a,b):
    out=[]
    for cp_ in itertools.combinations_with_replacement(range(6),a):
        for cn in itertools.combinations_with_replacement(range(6),b): out.append(mono(*cp_,*[6+c for c in cn]))
    return out
def bd(t): return (sum(t[:6]),sum(t[6:]))
# ---- generator families: each is (index_list, weight_fn(x,y)->monomial) ; contributions symmetrized over G
blockdefs=[]
bil=monos_bideg(1,1)
def rep_set(cands):
    seen=set(); reps=[]
    for c in cands:
        k=canon(c)
        if k not in seen: seen.add(k); reps.append(c)
    return reps
if "W" in use:  # P-weighted:  mu * sum P_ij Q[(i,m),(j,m')] m m'  (N-weighted ones are images under swap)
    for tb in bideg:
        mb=(tb[0]-1-2, tb[1]-2)   # mu bidegree with m bilinear
        if min(mb)<0: continue
        for mu in rep_set(monos_bideg(*mb)):
            blockdefs.append(("W",mu,[(i,m) for i in range(3) for m in bil], (lambda X,Y,mu=mu: add(mu,X[1],Y[1],mono(vP(X[0],Y[0]))))))
if "S" in use:  # plain: mu * (sum Q[m,m'] m m') , m bilinear
    for tb in bideg:
        mb=(tb[0]-2,tb[1]-2)
        if min(mb)<0: continue
        for mu in rep_set(monos_bideg(*mb)):
            blockdefs.append(("S",mu,list(bil),(lambda X,Y,mu=mu: add(mu,X,Y))))
if "T" in use:  # P(x)N weighted, m bilinear
    for tb in bideg:
        mb=(tb[0]-3,tb[1]-3)
        if min(mb)<0: continue
        for mu in rep_set(monos_bideg(*mb)):
            blockdefs.append(("T",mu,[(i,k,m) for i in range(3) for k in range(3) for m in bil],(lambda X,Y,mu=mu: add(mu,X[2],Y[2],mono(vP(X[0],Y[0]),vN(X[1],Y[1]))))))
LPC=[]
if "LP" in use:
    def pol(e): return sp.Poly(sp.expand(e),*allv).as_dict()
    gens=[({mono():1},(0,0))]
    for M,o in ((P,0),(N,1)):
        for i,j in itertools.combinations(range(3),2): gens.append((pol(M[i,i]*M[j,j]-M[i,j]**2),(2,0) if o==0 else (0,2)))
        gens.append((pol(M.det()),(3,0) if o==0 else (0,3)))
    seen=set()
    for g,(gp,gn) in gens:
        for tb in bideg:
            if tb[0]-gp<0 or tb[1]-gn<0: continue
            for mo in monos_bideg(tb[0]-gp,tb[1]-gn):
                col={}
                for e,c in g.items():
                    t=add(e,mo); col[t]=col.get(t,0)+float(c)
                key=tuple(sorted(col.items()))
                ck=min(tuple(sorted((gact(t,A),c) for t,c in col.items())) for A in ACT)
                if ck in seen: continue
                seen.add(ck); LPC.append(col)
def symcontrib(t):  # orbit sum of monomial t (over all 12 group elements)
    out={}
    for A in ACT:
        s=gact(t,A); out[s]=out.get(s,0)+1.0
    return out
def symcol(col):
    out={}
    for t,c in col.items():
        for A in ACT:
            s=gact(t,A); out[s]=out.get(s,0)+c
    return out
LPC=[symcol(c) for c in LPC]
print("blocks",len(blockdefs),"sizes",[len(b[2]) for b in blockdefs][:10],"... LP cols",len(LPC),"t=%.0fs"%(time.time()-T0),flush=True)
if PLANT:
    rng=np.random.default_rng(2); newPD={}
    for bi in (0,2):
        _,_,ix,w=blockdefs[bi]; n=len(ix); Gm=rng.normal(size=(n,3)); Q=Gm@Gm.T
        for x in range(n):
            for y in range(n):
                for s_,cnt in symcontrib(w(ix[x],ix[y])).items(): newPD[s_]=newPD.get(s_,0)+Q[x,y]*cnt
    for t,c in LPC[5].items(): newPD[t]=newPD.get(t,0)+3*c
    PD={t:c for t,c in newPD.items() if abs(c)>1e-12}
    print("planted target terms",len(PD))
# ---- pruning
supp=set(PD)
alive=[list(range(len(b[2]))) for b in blockdefs]; lpalive=set(range(len(LPC)))
changed=True
while changed:
    changed=False; free=set(); posonly={}
    for bi,(_,_,ix,w) in enumerate(blockdefs):
        al=alive[bi]
        for a in range(len(al)):
            for c in range(a,len(al)):
                t=w(ix[al[a]],ix[al[c]])
                orb=[gact(t,A) for A in ACT]
                if a==c:
                    for s in orb: posonly.setdefault(s,[]).append(('g',bi,al[a]))
                else: free.update(orb)
    for j in lpalive:
        for t,cf in LPC[j].items():
            if cf<0: free.add(t)
            else: posonly.setdefault(t,[]).append(('l',j))
    for t,lst in posonly.items():
        if t in supp or t in free: continue
        for it in lst:
            if it[0]=='g':
                if it[2] in alive[it[1]]: alive[it[1]].remove(it[2]); changed=True
            elif it[1] in lpalive: lpalive.discard(it[1]); changed=True
sizes=[len(a) for a in alive]
print("pruned sizes (nonzero)",sorted([s for s in sizes if s],reverse=True)[:15],"n blocks",sum(1 for s in sizes if s),"LP",len(lpalive),"t=%.0fs"%(time.time()-T0),flush=True)
# ---- assemble
keys={}
def K(t):
    if t not in keys: keys[t]=len(keys)
    return keys[t]
for t in PD: K(t)
R=[];C=[];V=[];ncol=0;psd=[]
for bi,(_,_,ix,w) in enumerate(blockdefs):
    al=alive[bi]; n=len(al)
    if n==0: continue
    start=ncol; k=0
    for j in range(n):
        for i in range(j+1):
            t=w(ix[al[i]],ix[al[j]]); sc=1.0 if i==j else 2.0/np.sqrt(2)
            for s,cnt in symcontrib(t).items(): R.append(K(s)); C.append(start+k); V.append(sc*cnt)
            k+=1
    ncol+=k; psd.append((start,n))
lp_start=ncol
for j in sorted(lpalive):
    for t,cf in LPC[j].items(): R.append(K(t)); C.append(ncol); V.append(cf)
    ncol+=1
M_=len(keys)
Aeq=sps.csr_matrix((V,(R,C)),shape=(M_,ncol)); b_eq=np.zeros(M_)
for t,c in PD.items(): b_eq[keys[t]]=float(c)
# L1 slack: Aeq x + sp - sm = b ; minimize sum(sp+sm)
ntot=ncol+2*M_
Aeq2=sps.hstack([Aeq,sps.identity(M_),-sps.identity(M_)]).tocsc()
A=sps.vstack([Aeq2,-sps.identity(ntot,format='csc')]).tocsc(); b=np.concatenate([b_eq,np.zeros(ntot)])
cl=[clarabel.ZeroConeT(M_)]+[clarabel.PSDTriangleConeT(n) for _,n in psd]+[clarabel.NonnegativeConeT(ntot-lp_start)]
qv=np.concatenate([np.zeros(ncol),np.ones(2*M_)])
print("vars",ncol,"eq",M_,"psd cones",len(psd),"t=%.0fs"%(time.time()-T0),flush=True)
st=clarabel.DefaultSettings(); st.verbose=False; st.max_iter=300
sol=clarabel.DefaultSolver(sps.csc_matrix((ntot,ntot)),qv,A,b,cl,st).solve()
x=np.array(sol.x)[:ncol]; print('L1 residual',sol.obj_val,'scale',np.abs(b_eq).sum())
print(multname,sorted(use),"STATUS",sol.status,"iters",sol.iterations,"eq residual",np.abs(Aeq@x-b_eq).max(),"t=%.0fs"%(time.time()-T0),flush=True)
pickle.dump({'x':x,'psd':psd,'lp_start':lp_start,'keys':keys,'z':np.array(sol.z)[:M_]},open('symcert_%s_%s.pkl'%(multname,'_'.join(sorted(use))),'wb'))
