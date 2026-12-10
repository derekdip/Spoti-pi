import random, numpy as np, itertools, collections
exec(open('wm_big.py').read().split("random.seed(7)\nqq")[0])
random.seed(21)
# (1) WM <=> one-arc convex order for every r (all pairs, small N)
agree=tot=0
for N in range(4,11):
    for a in range(1,N//2+1):
        cls={}
        for pos in itertools.combinations(range(N),a):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        for W in cls:
            for W2 in cls:
                if W==W2: continue
                wm=all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1))
                k,k2=runs(W,0),runs(W2,0); n=len(k)
                one=all(majorized(sorted(sum(k2[(s+t)%n] for t in range(r)) for s in range(n)),
                                  sorted(sum(k[(s+t)%n] for t in range(r)) for s in range(n))) for r in range(1,n))
                tot+=1; agree+= wm==one
print("(1) WM == one-arc order:",agree,"/",tot)
# (2) adjacent transfer i->i+1 in k is a WM move <=> D_r>=1 for r=1..n-1
agree=tot=0
for trial in range(20000):
    n=random.randint(2,9); k=[random.randint(0,4) for _ in range(n)]
    i=random.randrange(n)
    if k[i]==0: continue
    k2=k[:]; k2[i]-=1; k2[(i+1)%n]+=1
    # build words: B then A^k
    W=tuple(x for kk in k for x in [1]+[0]*kk); W2=tuple(x for kk in k2 for x in [1]+[0]*kk)
    wm=wmaj(W2,W)
    D=0; ok=True
    for r in range(1,n):
        D+=k[(i-(r-1))%n]-k[(i+r)%n]
        if D<1: ok=False
    tot+=1; agree+= wm==ok
print("(2) adjacent WM <=> positive path:",agree,"/",tot)
