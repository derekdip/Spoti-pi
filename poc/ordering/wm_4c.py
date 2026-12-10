import itertools, collections, random
exec(open('wm_4.py').read().split("res=collections.Counter()")[0])
random.seed(7)
def wmaj(W2,W): return all(majorized(wins(W2,l),wins(W,l)) for l in range(1,len(W)))
res=collections.Counter(); ex={}; npairs=0; blk=blkf=0; blkex=[]
for trial in range(4000):
    N=random.randint(14,20); n=random.randint(6,N//2)   # n B's (=1) <= m A's
    pos=random.sample(range(N),n); W=tuple(1 if i in pos else 0 for i in range(N))
    p=random.randrange(N)
    if W[p]==W[(p+1)%N]: continue
    W2=list(W); W2[p],W2[(p+1)%N]=W2[(p+1)%N],W2[p]; W2=tuple(W2)
    if not wmaj(W2,W):
        W,W2=W2,W
        if not wmaj(W2,W): continue
    npairs+=1
    k,k2=runs(W,0),runs(W2,0); m=sum(k)
    for a,b,c in itertools.product(range(1,n),repeat=3):
        d=n-a-b-c
        if d<1: continue
        beta=(a,b,c,d); r=a+c
        if any(sum(beta[(s+i)%4] for i in range(L))==r for s in range(4) for L in (1,2,3)): continue
        o1=orbit(k,a,b,c); o2=orbit(k2,a,b,c); both=b+d==r
        if both: o1=sorted(o1+[m-x for x in o1]); o2=sorted(o2+[m-x for x in o2])
        ok=majorized(o2,o1); key=('S13+S24' if both else 'pure S13','ok' if ok else 'FAIL')
        res[key]+=1; ex.setdefault(key,(W2,W,beta))
    if trial%4==0:   # full block lemma on a subsample
        for beta in compositions(n):
            if len(beta)>6: continue
            for r in range(1,n):
                A=Fbeta(k,beta,r)
                if A:
                    blk+=1
                    if not majorized(Fbeta(k2,beta,r),A): blkf+=1; len(blkex)<3 and blkex.append((W2,W,beta,r))
print("sparse-view WM swap pairs",npairs)
for k,v in sorted(res.items()): print(k,v,ex[k])
print("block lemma (<=6 blocks) subsample:",blkf,"/",blk,blkex)
