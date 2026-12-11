exec(open(__file__.replace('arc_counts_monotone','arc_counts_lib')).read().split('viol=Counter()')[0])
def Nle(cfg,i,l): return sum(v for (a,b),v in cfg.items() if a<=i and b<=l)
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
                    tot+=1
                    if Nle(c1,i,l)<Nle(c0,i,l): viol[j]+=1
print(tot,viol)
