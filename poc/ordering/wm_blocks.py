import itertools, collections
exec(open('wm_proof.py').read().split("# 1) identity")[0])
def compositions(n):
    for c in range(1,n):
        for cuts in itertools.combinations(range(1,n),c):
            pts=(0,)+cuts+(n,); yield tuple(pts[i+1]-pts[i] for i in range(len(pts)-1))
def Fbeta(k,beta,r):
    n=len(k); out=[]
    for off in range(n):
        starts=[off]; 
        for b in beta[:-1]: starts.append((starts[-1]+b)%n)
        kap=[sum(k[(s+t)%n] for t in range(b)) for s,b in zip(starts,beta)]
        c=len(beta)
        for mask in range(1,2**c-1):
            if sum(beta[i] for i in range(c) if mask>>i&1)==r:
                out.append(sum(kap[i] for i in range(c) if mask>>i&1))
    return sorted(out)
tot=fail=0; ex=[]; failpat=collections.Counter()
for N in range(5,11):
    for a in range(2,N//2+1):
        cls={}
        for pos in itertools.combinations(range(N),a):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        for W in cls:
            for W2 in cls:
                if W==W2 or not all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1)): continue
                k,k2=runs(W,0),runs(W2,0); n=len(k)
                for beta in compositions(n):
                    for r in range(1,n):
                        A=Fbeta(k,beta,r)
                        if not A: continue
                        tot+=1
                        if not majorized(Fbeta(k2,beta,r),A):
                            fail+=1; failpat[len(beta)]+=1; len(ex)<4 and ex.append((W2,W,beta,r))
print("block-pattern checks",tot,"failures",fail,"by #blocks",dict(failpat),ex)
