"""Two-sided Jensen: tr W is log-convex & dihedral-invariant in the A-run vector (needs B>=0 in A's
eigenbasis) and in the B-run vector (needs A>=0 in B's eigenbasis).  Coverage: for how many
non-Christoffel cyclic words does c_A in conv(D.kA) or c_B in conv(D.kB) hold?  Which survive?"""
import numpy as np, itertools, sys
from scipy.optimize import linprog
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def runs(w,letter):  # runs of `letter` before each occurrence of the other letter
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
Nmax=int(sys.argv[1]); tot=0; okA=0; okB=0; either=0; left=[]
for N in range(3,Nmax+1):
    for m in range(1,N):
        C=canon(christ(m,N)); seen=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            w=canon(tuple(w)); rw=canon(tuple(reversed(w)))
            key=min(w,rw)
            if key in seen or w==C or rw==C: continue
            seen.add(key); tot+=1
            a=in_hull(runs(C,1),orbit(runs(w,1))); b=in_hull(runs(C,0),orbit(runs(w,0)))
            okA+=a; okB+=b; either+= (a or b)
            if not (a or b): left.append((m,N,''.join('A' if x else 'B' for x in w)))
print(f"non-Christoffel dihedral classes: {tot}; A-run Jensen: {okA}; B-run Jensen: {okB}; either: {either}; neither: {tot-either}")
for x in left[:25]: print(x)
