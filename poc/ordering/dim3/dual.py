"""Extract LP derivations (dual certificates) for words that plain Jensen chains don't reach.
Prints the positive combination of constraints proving x_W - x_C >= 0."""
import numpy as np, itertools, sys, io, contextlib
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv=['x','3']; from jgraph import canon,dcanon,christ,runs,dorbit,levels,hull
N=int(sys.argv_[1]) if False else int(__import__('os').environ.get('NN','9'))
targets=__import__('os').environ.get('TG','BBABABBAA').split(',')
nodes=sorted({dcanon(tuple(w)) for w in itertools.product((0,1),repeat=N)})
idx={w:i for i,w in enumerate(nodes)}; S=lambda w:''.join('A' if x else 'B' for x in w)
rows=[]; desc=[]
for m in range(1,N):
    cls=[w for w in nodes if sum(w)==m]; groups={}
    for w in cls:
        for sig,cur in levels(w):
            if sum(cur) in (0,len(cur)): continue
            for letter in (0,1): groups.setdefault((sig,letter,sum(cur),len(cur)),[]).append((w,runs(cur,letter)))
    for key,lst in groups.items():
        for w,k in lst:
            orb=dorbit(k)
            for w2,k2 in lst:
                if w2!=w and hull(k2,orb): rows.append({idx[w2]:1,idx[w]:-1}); desc.append(f"J[lvl{len(key[0])},{'XY'[key[1]]}-runs]: {S(w2)} <= {S(w)}")
for V in nodes:
    seen=set()
    for c in range(N):
        sig=lambda i:(c-i)%N
        fixed=[i for i in range(N) if sig(i)==i]
        side1=[i for i in range(N) if i not in fixed and ((2*i-c)%(2*N))< N]
        side2=[i for i in range(N) if i not in fixed and i not in side1]
        W1=list(V); W2=list(V)
        for i in side2: W1[i]=V[sig(i)]
        for i in side1: W2[i]=V[sig(i)]
        W1=dcanon(tuple(W1)); W2=dcanon(tuple(W2))
        if {W1,W2}=={V} or (W1,W2) in seen: continue
        seen.add((W1,W2))
        r={}; r[idx[V]]=r.get(idx[V],0)+2; r[idx[W1]]=r.get(idx[W1],0)-1; r[idx[W2]]=r.get(idx[W2],0)-1
        rows.append(r); desc.append(f"RP: 2·{S(V)} <= {S(W1)} + {S(W2)}")
M=lil_matrix((len(rows),len(nodes)))
for i,r in enumerate(rows):
    for j,v in r.items(): M[i,j]=v
for T in targets:
    W=dcanon(tuple(1 if ch=='A' else 0 for ch in T)); m=sum(W); C=dcanon(christ(m,N))
    c=np.zeros(len(nodes)); c[idx[W]]=1; c[idx[C]]=-1
    res=linprog(c,A_ub=M.tocsr(),b_ub=np.zeros(len(rows)),bounds=[(None,None)]*len(nodes),method='highs')
    print(f"\n== {T} (m={m}), Christoffel {S(C)}: LP status {res.status}, value {res.fun}")
    if res.status!=0: continue
    y=-res.ineqlin.marginals
    for i in np.argsort(-y):
        if y[i]>1e-9: print(f"  {y[i]:.4f} × {desc[i]}")
