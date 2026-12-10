"""MODE full: all Jensen families; A0: only A-run Jensen at level 0 (valid for A pos. diagonal,
B entrywise >=0); none: RP only.
Do Jensen (convexity in run coordinates, all tree levels) + reflection positivity (RP)
IMPLY  log tr W >= log tr C  for every cyclic word W of length N?   Pure LP over unknowns
x_w = log tr w (all words of length N, all letter counts).
  Jensen:  x_{w'} <= x_w            (w' run vector in conv(dihedral orbit of w's), same level/letters)
  RP:      2 x_V <= x_{W1} + x_{W2}  (reflection through any axis; needs PD letters)
For each word W: minimize x_W - x_{C(counts of W)}; bounded (=0) means implied; unbounded means not."""
import numpy as np, itertools, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
sys.path.insert(0,'.')
from jgraph import canon,dcanon,christ,runs,dorbit,levels,hull
N=int(sys.argv[1]); MODE=sys.argv[2] if len(sys.argv)>2 else 'full'
nodes=sorted({dcanon(tuple(w)) for w in itertools.product((0,1),repeat=N)})
idx={w:i for i,w in enumerate(nodes)}
rows=[]   # each row: dict var->coef, constraint sum <= 0
# Jensen edges
for m in range(1,N):
    cls=[w for w in nodes if sum(w)==m]; groups={}
    for w in cls:
        for sig,cur in levels(w):
            if sum(cur) in (0,len(cur)): continue
            for letter in (0,1):
                if MODE=='A0' and not (sig==() and letter==1): continue
                if MODE=='L0' and sig!=(): continue
                if MODE=='none': continue
                groups.setdefault((sig,letter,sum(cur),len(cur)),[]).append((w,runs(cur,letter)))
    for key,lst in groups.items():
        for w,k in lst:
            orb=dorbit(k)
            for w2,k2 in lst:
                if w2!=w and hull(k2,orb): rows.append({idx[w2]:1,idx[w]:-1})
nJ=len(rows)
# RP edges
def reflect_words(V):
    out=set()
    for c in range(N):
        sig=lambda i:(c-i)%N
        fixed=[i for i in range(N) if sig(i)==i]
        # walk from a starting point: choose arc1 = positions reachable going +1 from first fixed point (or bond)
        if fixed: start=fixed[0]
        else: start=None
        # define arc1: positions i with i "on one side": use ordering t=(i - c/2) mod N in (0, N/2)
        side1=[i for i in range(N) if i not in fixed and ((2*i-c)%(2*N))< N]
        side2=[i for i in range(N) if i not in fixed and i not in side1]
        W1=list(V); W2=list(V)
        for i in side2: W1[i]=V[sig(i)]
        for i in side1: W2[i]=V[sig(i)]
        out.add((dcanon(tuple(W1)),dcanon(tuple(W2))))
    return out
for V in nodes:
    for W1,W2 in reflect_words(V):
        if {W1,W2}=={V}: continue
        r={}; r[idx[V]]=r.get(idx[V],0)+2; r[idx[W1]]=r.get(idx[W1],0)-1; r[idx[W2]]=r.get(idx[W2],0)-1
        rows.append(r)
print(f"MODE={MODE} N={N}: words {len(nodes)}, Jensen rows {nJ}, RP rows {len(rows)-nJ}",flush=True)
M=lil_matrix((len(rows),len(nodes)))
for i,r in enumerate(rows):
    for j,v in r.items(): M[i,j]=v
M=M.tocsr()
notimp=[]
for W in nodes:
    m=sum(W)
    if m in (0,N): continue
    C=dcanon(christ(m,N))
    if W==C: continue
    c=np.zeros(len(nodes)); c[idx[W]]=1; c[idx[C]]=-1
    res=linprog(c,A_ub=M,b_ub=np.zeros(len(rows)),bounds=[(-1e3,1e3)]*len(nodes),method='highs')
    if res.fun< -1e-7: notimp.append((m,''.join('A' if x else 'B' for x in W),round(res.fun,3)))
print("words where Jensen+RP do NOT imply minimality:",len(notimp)); print(notimp[:20])
