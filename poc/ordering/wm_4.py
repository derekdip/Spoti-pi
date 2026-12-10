import itertools, collections
exec(open('wm_blocks.py').read().split("tot=fail=0")[0])
def orbit(k,a,b,c):
    n=len(k); return sorted(sum(k[(t+i)%n] for i in range(a))+sum(k[(t+a+b+i)%n] for i in range(c)) for t in range(n))
res=collections.Counter(); ex={}
pairs=[]
for N in range(5,12):
    for m in range(2,N//2+1):
        cls={}
        for pos in itertools.combinations(range(N),m):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        for W in cls:
            for W2 in cls:
                if W!=W2 and all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1)): pairs.append((W,W2))
for W,W2 in pairs:
    for (k,k2) in ((runs(W,0),runs(W2,0)),(runs(W,1),runs(W2,1))):   # both A-runs and B-runs views
        n=len(k)
        for a,b,c in itertools.product(range(1,n),repeat=3):
            d=n-a-b-c
            if d<1: continue
            ok=majorized(orbit(k2,a,b,c),orbit(k,a,b,c))
            # coincidence: does r=a+c equal some contiguous block-sum of beta=(a,b,c,d)?
            beta=(a,b,c,d); r=a+c
            coin=any(sum(beta[(s+i)%4] for i in range(L))==r for s in range(4) for L in (1,2,3) if not (L==2 and s in (0,2) and False))
            # exclude the S={1,3},{2,4} themselves (not contiguous anyway); contiguous includes pairs (s,s+1)
            key=('ok' if ok else 'FAIL', 'coincidence' if coin else 'generic', 'b==d' if b==d else 'b!=d')
            res[key]+=1; ex.setdefault(key,(W2,W,beta))
for k,v in sorted(res.items()): print(k,v,ex[k])
