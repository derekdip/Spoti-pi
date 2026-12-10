# For each uneven composition k: does conv(dihedral orbit of k) contain an integer vector with entries in {q,q+1}?
import itertools, numpy as np
from scipy.optimize import linprog
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def canon(k):
    n=len(k); return min(min(tuple(k[(i+t)%n] for i in range(n)) for t in range(n)), min(tuple(k[(t-i)%n] for i in range(n)) for t in range(n)))
def orbit(k,group):
    n=len(k); O={tuple(k[(i+t)%n] for i in range(n)) for t in range(n)}
    if group=='dihedral': O|={tuple(k[(t-i)%n] for i in range(n)) for t in range(n)}
    return sorted(O)
def in_hull(pt,O):
    O=np.array(O,float).T; r=len(O[0])
    res=linprog(np.zeros(r),A_eq=np.vstack([O,np.ones(r)]),b_eq=np.concatenate([pt,[1]]),bounds=[(0,None)]*r,method='highs')
    return res.status==0
for group in ('cyclic','dihedral'):
    tot=fail=0; ex=[]; seen=set()
    for n in range(3,10):
        for m in range(2,14):
            if n+m>17: continue
            q,r=divmod(m,n)
            bal=[tuple(q+1 if i in S else q for i in range(n)) for S in itertools.combinations(range(n),r)]
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                c=canon(k)
                if c in seen: continue
                seen.add(c); tot+=1
                O=orbit(k,group)
                if not any(in_hull(np.array(b,float),O) for b in bal):
                    fail+=1; len(ex)<8 and ex.append(k)
    print(group,": uneven necklaces",tot,"hull has NO balanced integer point:",fail, ex)
