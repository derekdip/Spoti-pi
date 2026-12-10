"""(1) Fraction of positive-class pairs doubly positive at tree depth<=D (robust version).
(2) Conjecture test restricted to pairs that ARE doubly positive to depth 6: all words N<=12.
(3) Class a: is the conjecture certified by the inequalities VALID there (A-run Jensen at level 0 + RP)?
    -> answered by jrp_lp MODE A0 (misses words at N=9), recorded separately."""
import numpy as np, itertools, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dpos import nonneg_in as _nn, gen
def nn(Y,X):
    try: return _nn(Y,X)
    except np.linalg.LinAlgError: return False
def dp_depth(A,B,D):
    front=[(A,B)]
    for depth in range(D+1):
        if not all(nn(Y,X) and nn(X,Y) for X,Y in front): return depth-1
        front=[c for X,Y in front for c in ((X,X@Y),(X@Y,Y))]
        front=[(X/np.trace(X),Y/np.trace(Y)) for X,Y in front]
    return D
christ=lambda m,N: tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w): return min(min(w[i:]+w[:i] for i in range(len(w))), min(w[::-1][i:]+w[::-1][:i] for i in range(len(w))))
classes={N:{m:sorted({canon(w) for w in itertools.product((0,1),repeat=N) if sum(w)==m}) for m in range(1,N)} for N in range(4,13)}
def trw(w,A,B):
    M=np.eye(len(A))
    for x in w: M=M@(A if x else B)
    return np.trace(M)
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
dp=[]; hist={}
for kind in 'ap':
  for d in (3,4):
    for t in range(400):
        A,B=gen(kind,d,rng); k=dp_depth(A,B,6); hist[(kind,d,k)]=hist.get((kind,d,k),0)+1
        if k==6: dp.append((kind,d,A,B))
print("depth histogram (kind,d,max depth ok):",dict(sorted(hist.items())))
print("pairs DP to depth 6:",len(dp))
bad=0;tot=0;worst=9
for kind,d,A,B in dp:
    for N,cl in classes.items():
        for m,ws in cl.items():
            tc=trw(christ(m,N),A,B)
            for w in ws:
                r=trw(w,A,B)/tc; tot+=1; worst=min(worst,r)
                if r<1-1e-9: bad+=1
print(f"conjecture on DP pairs: violations {bad}/{tot}, min ratio {worst}")
