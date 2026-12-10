"""Level-0 B-run Jensen rows: pairs (w2,w), same A-skeleton count, with B-run vector of w2 in the
dihedral hull of w's B-run vector => (if log tr were convex in B-runs) tr w2 <= tr w.
Test these pairwise inequalities directly in class a (A pos. diagonal, B entrywise-pos PD)."""
import numpy as np, itertools, sys, os, io, contextlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv_s=sys.argv; sys.argv=['x','3']; from jgraph import dcanon,runs,dorbit,hull; sys.argv=sys.argv_s
from scipy.optimize import minimize
Nmax=int(sys.argv[1]); S=lambda w:''.join('A' if x else 'B' for x in w)
pairs=[]
for N in range(4,Nmax+1):
    nodes=sorted({dcanon(w) for w in itertools.product((0,1),repeat=N)})
    for m in range(1,N):
        cls=[w for w in nodes if sum(w)==m]; groups={}
        for w in cls: groups.setdefault(None,[]).append((w,runs(w,0)))
        for w,k in groups[None]:
            orb=dorbit(k)
            for w2,k2 in groups[None]:
                if w2!=w and len(k2)==len(k) and hull(k2,orb): pairs.append((S(w2),S(w)))
print("B-run level-0 Jensen pairs:",len(pairs),flush=True)
def tr(w,A,B):
    M=np.eye(len(A))
    for ch in w: M=M@(A if ch=='A' else B)
    return np.trace(M)
rng=np.random.default_rng(0); worst={}
for t in range(1500):
    d=rng.integers(3,6); A=np.diag(np.exp(rng.normal(0,2,d))); G=np.exp(rng.normal(0,2,(d,d))); B=G@G.T
    A/=np.trace(A); B/=np.trace(B)
    for p in pairs:
        r=np.log(tr(p[1],A,B))-np.log(tr(p[0],A,B)); worst[p]=min(worst.get(p,9),r)
bad=sorted([(v,p) for p,v in worst.items() if v<-1e-10])
print("random class a: violated pairs",len(bad),"of",len(pairs)); print(bad[:10])
def aconst(w):
    k=runs(tuple(1 if c=='A' else 0 for c in w),1); return len(set(k))==1
from collections import Counter
print("violated pairs with constant A-run vector in w2 and w:",[ (v,p) for v,p in bad if aconst(p[0]) and aconst(p[1])][:5])
print("A-run-constancy among violated:",Counter((aconst(p[0]),aconst(p[1])) for v,p in bad))
