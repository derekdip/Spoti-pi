import itertools, collections
exec(open('wm_4.py').read().split("res=collections.Counter()")[0])
res=collections.Counter(); ex={}; blockfail_dense=0; blocktot_dense=0
pairs=[]
for N in range(5,12):
    for m in range(1,N):
        cls={}
        for pos in itertools.combinations(range(N),m):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        for W in cls:
            for W2 in cls:
                if W!=W2 and all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1)): pairs.append((W,W2))
for W,W2 in pairs:
    k,k2=runs(W,0),runs(W2,0); n=len(k); m=sum(k)
    dense = n>m
    for a,b,c in itertools.product(range(1,n),repeat=3):
        d=n-a-b-c
        if d<1: continue
        beta=(a,b,c,d); r=a+c
        contig=any(sum(beta[(s+i)%4] for i in range(L))==r for s in range(4) for L in (1,2,3))
        both = (b+d==r)
        o1=orbit(k,a,b,c); o2=orbit(k2,a,b,c)
        if both: o1=sorted(o1+[m-x for x in o1]); o2=sorted(o2+[m-x for x in o2])
        ok=majorized(o2,o1)
        key=('dense n>m' if dense else 'sparse n<=m','contig' if contig else ('S13+S24' if both else 'pure S13'),'ok' if ok else 'FAIL')
        res[key]+=1; ex.setdefault(key,(W2,W,beta))
for k,v in sorted(res.items()): print(k,v,ex[k])
