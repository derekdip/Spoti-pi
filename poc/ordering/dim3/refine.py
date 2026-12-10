"""Class a certificate search with A refined: A = A'^r (A' = A^{1/r} still positive diagonal).
Constraints over all cyclic words of length N' = N+(r-1)m in {A',B}: A'-run Jensen at level 0
(valid: B entrywise >=0 in A's eigenbasis) + all single-axis RP (valid: PD letters).
Target: for each (m,N) word W, is x_{W^(r)} >= x_{C^(r)} implied?   usage: N m r"""
import numpy as np, itertools, sys, os, io, contextlib
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    sv=sys.argv; sys.argv=['x','3']; from jgraph import dcanon,christ,runs,dorbit,hull; sys.argv=sv
N,m,r=map(int,sys.argv[1:4]); Np=N+(r-1)*m
S=lambda w:''.join('A' if x else 'B' for x in w)
nodes=sorted({dcanon(w) for w in itertools.product((0,1),repeat=Np)}); idx={w:i for i,w in enumerate(nodes)}
rows=[]
for mm in range(1,Np):
    lst=[(w,runs(w,1)) for w in nodes if sum(w)==mm]
    for w,k in lst:
        orb=dorbit(k)
        for w2,k2 in lst:
            if w2!=w and len(k2)==len(k) and hull(k2,orb): rows.append({idx[w2]:1,idx[w]:-1})
nJ=len(rows)
for V in nodes:
    seen=set()
    for c in range(Np):
        sig=lambda i:(c-i)%Np
        fixed=[i for i in range(Np) if sig(i)==i]
        s1=[i for i in range(Np) if i not in fixed and ((2*i-c)%(2*Np))<Np]; s2=[i for i in range(Np) if i not in fixed and i not in s1]
        W1=list(V);W2=list(V)
        for i in s2: W1[i]=V[sig(i)]
        for i in s1: W2[i]=V[sig(i)]
        W1=dcanon(tuple(W1));W2=dcanon(tuple(W2))
        if {W1,W2}=={V} or (W1,W2) in seen: continue
        seen.add((W1,W2)); row={}
        for j,v in ((idx[V],2),(idx[W1],-1),(idx[W2],-1)): row[j]=row.get(j,0)+v
        rows.append(row)
nRP=len(rows)-nJ
USEALT=os.environ.get('ALT','1')=='1'
pal=lambda u: u==u[::-1]
if USEALT:
  altset=set()
  for V in nodes:
    for k in range(2,Np+1):
        if Np%k: continue
        p=Np//k
        for s0 in range(p):
            R=V[s0:]+V[:s0]; P=R[:p]
            if R!=P*k: continue
            for cut in range(1,p):
                X,Y=P[:cut],P[cut:]
                if not(pal(X) and pal(Y)): continue
                for j in range(2,k+1):
                    if k%j: continue
                    U=dcanon((X*j+Y*j)*(k//j))
                    if U!=V: altset.add((idx[V],idx[U]))
  for a,b in altset: rows.append({a:1,b:-1})
print("ALT rows",len(rows)-nJ-nRP,flush=True)
M=lil_matrix((len(rows),len(nodes)))
for i,row in enumerate(rows):
    for j,v in row.items(): M[i,j]=v
M=M.tocsr()
ref=lambda w: tuple(x for a in w for x in ((1,)*r if a else (0,)))
C=dcanon(ref(christ(m,N))); miss=[]
orig=sorted({dcanon(w) for w in itertools.product((0,1),repeat=N) if sum(w)==m})
for w in orig:
    W=dcanon(ref(w))
    if W==C: continue
    c=np.zeros(len(nodes)); c[idx[W]]=1; c[idx[C]]=-1
    res=linprog(c,A_ub=M,b_ub=np.zeros(len(rows)),bounds=[(-1e3,1e3)]*len(nodes),method='highs')
    if res.fun<-1e-7: miss.append(S(w))
print(f"N={N} m={m} r={r} (N'={Np}): Jensen rows {nJ}, RP rows {nRP}; classes {len(orig)-1}, NOT certified: {len(miss)} {miss}",flush=True)
