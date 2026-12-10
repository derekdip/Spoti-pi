"""Christoffel-tree Jensen: purely combinatorial coverage test.
At each level the cyclic word is over letters {X,Y}.  If it is Christoffel: done (equality).
If the Christoffel run vector (for X-runs or for Y-runs) lies in the convex hull of the dihedral
orbit of the word's run vector: covered (Jensen, given log-convexity in that coordinate).
Else, if the runs of the majority letter all lie in {a,a+1}: substitute P=X^aY, Q=X^{a+1}Y and recurse.
Else: uncovered."""
import numpy as np, itertools, sys
from scipy.optimize import linprog
from functools import lru_cache
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def runs(w,letter):
    other=1-letter; j=w.index(other); w=w[j+1:]+w[:j+1]; k=[]; c=0
    for x in w:
        if x==letter: c+=1
        else: k.append(c); c=0
    return k
def orbit(k):
    n=len(k); o=[tuple(k[i:]+k[:i]) for i in range(n)]; o+=[tuple(reversed(x)) for x in o]; return sorted(set(o))
def in_hull(c,orb):
    V=np.array(orb,float).T; nv=V.shape[1]
    r=linprog(np.zeros(nv),A_eq=np.vstack([V,np.ones(nv)]),b_eq=np.concatenate([np.array(c,float),[1]]),bounds=[(0,None)]*nv,method='highs')
    return r.status==0
def is_christ(w):
    m=sum(w); N=len(w); C=canon(christ(m,N)); return canon(w)==C or canon(tuple(reversed(w)))==C
@lru_cache(None)
def cover(w, depth=0):
    m=sum(w); N=len(w)
    if m==0 or m==N: return 'trivial'
    if is_christ(w): return 'christoffel'
    C=christ(m,N)
    if in_hull(runs(C,1),orbit(runs(w,1))): return 'jensenX@%d'%depth
    if in_hull(runs(C,0),orbit(runs(w,0))): return 'jensenY@%d'%depth
    # majority letter
    maj=1 if m>=N-m else 0
    r=runs(w,maj); a=min(r)
    if max(r)-a<=1:
        # rewrite: each (maj^k other) block -> new letter: 1 if k==a+1 else 0
        new=tuple(1 if k==a+1 else 0 for k in r)
        if len(set(new))==1: return 'christoffel'
        return cover(canon(new),depth+1)
    return 'UNCOVERED@%d'%depth
Nmax=int(sys.argv[1]); from collections import Counter; cnt=Counter(); unc=[]
for N in range(3,Nmax+1):
    for m in range(1,N):
        seen=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            w=canon(tuple(w)); key=min(w,canon(tuple(reversed(w))))
            if key in seen: continue
            seen.add(key)
            if is_christ(w): continue
            res=cover(w); cnt[res.split('@')[0]]+=1
            if res.startswith('UNC'): unc.append((m,N,''.join('A' if x else 'B' for x in w),res))
print(dict(cnt)); print("uncovered examples:",unc[:15])
