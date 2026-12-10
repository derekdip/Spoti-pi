import itertools, collections
exec(open('gq_dual.py').read().split("seen=set()")[0])
def wins(W,l): N=len(W); return sorted(sum(W[(s+t)%N] for t in range(l)) for s in range(N))
def VW(W): N=len(W); a=sum(W)/N; return sum((x-l*a)**2 for l in range(1,N) for x in wins(W,l))
def wmaj(W2,W):  # every window-length multiset of W2 majorized by W's
    return all(majorized(wins(W2,l),wins(W,l)) for l in range(1,len(W)))
def wweak(W2,W): # weakly balanced: per l, sum of squares not larger
    return all(sum(x*x for x in wins(W2,l))<=sum(x*x for x in wins(W,l)) for l in range(1,len(W)))
C=collections.Counter(); ex=collections.defaultdict(list); seen=set()
for N in range(4,13):
    for W in itertools.product((0,1),repeat=N):
        if 0 not in W or 1 not in W: continue
        W=canon(W)
        if W in seen: continue
        seen.add(W)
        if is_chr(W): continue
        kA=runs(W,0)
        for p in range(N):
            if W[p]==W[(p+1)%N]: continue
            W2=list(W); W2[p],W2[(p+1)%N]=W2[(p+1)%N],W2[p]; W2=tuple(W2)
            s=safe(kA,runs(W2,0)); dv=VW(W2)-VW(W)
            key=(s, 'dV<0' if dv<-1e-9 else 'dV=0' if abs(dv)<1e-9 else 'dV>0', wmaj(W2,W))
            C[key]+=1; len(ex[key])<3 and ex[key].append((W,p))
for k,v in sorted(C.items()): print(k,v,ex[k][:2])
