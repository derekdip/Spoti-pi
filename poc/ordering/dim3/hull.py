"""Jensen route.  In the positive class (A pos. diagonal, B entrywise positive), k -> log tr W(k)
is convex on R^n (Laplace transform of a positive measure) and invariant under the dihedral group
D_n acting on run vectors k.  Hence tr C <= tr W(k) whenever the Christoffel run vector c lies in
conv(D_n . k).  Q1: for which compositions k does this hull condition hold (N<=16)?
Q2: in the positive-but-not-PD class, do Christoffel failures occur only at k failing the hull test?"""
import numpy as np, itertools, sys
from scipy.optimize import linprog
def comps(m,n):  # cyclic-dihedral classes of compositions of m into n nonneg parts
    seen=set(); out=[]
    for c in itertools.combinations(range(m+n-1),n-1):
        k=[]; prev=-1
        for x in c+(m+n-1,): k.append(x-prev-1); prev=x
        orb=[tuple(k[i:]+k[:i]) for i in range(n)]; orb+= [tuple(reversed(o)) for o in orb]
        key=min(orb)
        if key in seen: continue
        seen.add(key); out.append((key,sorted(set(orb))))
    return out
def christ_runs(m,n):
    N=m+n; w=[1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N)]
    j=w.index(0); w=w[j+1:]+w[:j+1]; k=[]; c=0
    for x in w:
        if x: c+=1
        else: k.append(c); c=0
    return tuple(k)
def in_hull(c,orb):
    V=np.array(orb,float).T; nv=V.shape[1]
    res=linprog(np.zeros(nv),A_eq=np.vstack([V,np.ones(nv)]),b_eq=np.concatenate([np.array(c,float),[1]]),bounds=[(0,None)]*nv,method='highs')
    return res.status==0
tot=0; fail=0; bad={}
Nmax=int(sys.argv[1])
for N in range(3,Nmax+1):
    for n in range(2,N):
        m=N-n; c=christ_runs(m,n)
        for key,orb in comps(m,n):
            if key==min([tuple(c[i:]+c[:i]) for i in range(n)]+[tuple(reversed(c[i:]+c[:i])) for i in range(n)]): continue
            tot+=1
            if not in_hull(c,orb): fail+=1; bad.setdefault((m,n),[]).append(key)
print(f"non-Christoffel classes {tot}, hull test FAILS for {fail}")
for mn in sorted(bad)[:12]: print(mn, bad[mn][:6])
import pickle; pickle.dump(bad,open('hull_bad.pkl','wb'))
