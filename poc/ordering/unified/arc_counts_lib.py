import itertools
from collections import Counter, defaultdict
def configs(s,j):
    N=len(s); Bs=[i for i in range(N) if s[i]=='B']; As=[i for i in range(N) if s[i]=='A']
    out=Counter()
    for bs in itertools.combinations(Bs,j):
        segs=[]
        for i,b in enumerate(bs):
            nb=bs[(i+1)%j]
            if nb<=b: nb+=N
            segs.append([a if a>b else a+N for a in As if b < (a if a>b else a+N) < nb])
        for choice in itertools.product(*segs):
            e1=e2=0
            for b,a in zip(bs,choice):
                for p in range(b+1,a):
                    if s[p%N]=='A': e1+=1
                    else: e2+=1
            out[(e1,e2)]+=1
    return out
def Ncum(cfg,i,l): return sum(v for (a,b),v in cfg.items() if a>=i and b>=l)
def word(k): return ''.join('A'*ki+'B' for ki in k)
viol=Counter(); tot=0
for n in range(2,7):
  for m in range(1,9 if n<6 else 7):
    for k in itertools.product(range(m+1),repeat=n):
        if sum(k)!=m or k[0]==0: continue
        D=[sum(k[(-t)%n]-k[(1+t)%n] for t in range(ss)) for ss in range(1,n)]
        if min(D)<1: continue
        kp=list(k); kp[0]-=1; kp[1%n]+=1
        s,sp_=word(k),word(kp)
        for j in range(1,min(m,n)+1):
            c0=configs(s,j); c1=configs(sp_,j)
            for i in range(0,m+1):
                for l in range(0,n+1):
                    dN=Ncum(c1,i,l)-Ncum(c0,i,l); tot+=1
                    if (i>=1 and l>=1) or (i==0 and l==0):
                        if dN<0: viol['inner<0',j]+=1
                    else:
                        if dN>0: viol['marg>0',j]+=1
print(tot,viol)
