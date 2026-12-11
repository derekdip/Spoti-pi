"""Which single extra inequality unlocks n=6..12 in the J+RP+E LP?  Try adding rows
X(n): y(1,2,3)>=y(2,2,2) style 'unit interior step' rows F(c,p,q) >= F(c,p+1,q-1) for p<c<q (p+1<=c)."""
import numpy as np, sys
from scipy.optimize import linprog
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lp3 import build, canon
def certify_with(n,extra):
    trip,idx,Aub=build(n); rows=[r for r in Aub]
    for (big,small) in extra:
        if sum(big)!=n: continue
        v=np.zeros(len(trip)); v[idx[canon(small)]]+=1; v[idx[canon(big)]]-=1; rows.append(v)
    Aub=np.array(rows); bal=canon((n//3+(1 if i<n%3 else 0)) for i in range(3)); fails=[]
    for t in trip:
        if t==bal: continue
        c=np.zeros(len(trip)); c[idx[t]]=1; c[idx[bal]]=-1
        r=linprog(c,A_ub=Aub,b_ub=np.zeros(len(Aub)),bounds=[(None,None)]*len(trip),method='highs')
        if r.status==3 or (r.status==0 and r.fun< -1e-9): fails.append(t)
    return len(trip)-1,fails
N=int(sys.argv[1]) if len(sys.argv)>1 else 13
steps=lambda n: [((c,p,n-c-p),(c,p+1,n-c-p-1)) for c in range(1,n) for p in range(0,n) if p+1<=c and n-c-p-1>=p+1 and n-c-p>=c]
for n in range(6,N):
    S=steps(n)
    tot,f=certify_with(n,S); print(f"n={n}: with ALL unit steps p+1<=c<=q: {tot-len(f)}/{tot} {f if f else ''}",flush=True)
    single=[]
    for s in S:
        tot,f=certify_with(n,[s])
        if not f: single.append(s)
    print(f"      single steps that alone suffice: {single}",flush=True)
