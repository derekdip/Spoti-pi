import itertools, collections
exec(open('gq_dual.py').read().split("seen=set()")[0])
def table(k):
    n=len(k); T=collections.Counter()
    for mask in range(1,2**n-1):
        T[(bin(mask).count('1'), sum(k[i] for i in range(n) if mask>>i&1), arcs(mask,n))]+=1
    return T
hyp={'swap r,K':lambda r,K,j:(K,r,j),'K+j? ':lambda r,K,j:(K+j,r-j,j),'r-j,K+j':lambda r,K,j:(K+j,r-j,j),'K-j,r+j':lambda r,K,j:(K-j,r+j,j)}
ok={h:0 for h in hyp}; tot=0; ex=None
for N in range(4,12):
    for W in itertools.product((0,1),repeat=N):
        if 0 not in W or 1 not in W or W!=canon(W): continue
        kA=runs(W,0); gB=runs(W,1)
        if len(kA)<2 or len(gB)<2: continue
        TA=table(kA); TB=table(gB); tot+=1
        for h,f in hyp.items():
            if all(TB.get(f(*key),0)==v for key,v in TA.items()): ok[h]+=1
        if ex is None and N==6: ex=(W,kA,gB,sorted(TA.items()),sorted(TB.items()))
print(tot,ok); print(ex)
