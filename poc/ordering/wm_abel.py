import random, numpy as np, collections
exec(open('wm_big.py').read().split("random.seed(7)\nqq")[0])
random.seed(5); Pc={}
tot=collections.Counter(); f=collections.Counter(); ex={}
for trial in range(6000):
    N=random.randint(8,20); n=random.randint(3,N//2)
    pos=random.sample(range(N),n); W=tuple(1 if i in pos else 0 for i in range(N))
    p=random.randrange(N)
    if W[p]==W[(p+1)%N]: continue
    W2=list(W); W2[p],W2[(p+1)%N]=W2[(p+1)%N],W2[p]; W2=tuple(W2)
    if not wmaj(W2,W):
        W,W2=W2,W
        if not wmaj(W2,W): continue
    k,k2=np.array(runs(W,0)),np.array(runs(W2,0))
    if n not in Pc: Pc[n]=prep(n)
    for r,(Mat,J) in Pc[n].items():
        for Jmax in range(1,int(J.max())+1):
            w=(J<=Jmax).astype(float); tot[Jmax]+=1
            if not cx_leq(Mat@k2,Mat@k,w): f[Jmax]+=1; ex.setdefault(Jmax,(W2,W,r))
print({j:(f[j],tot[j]) for j in sorted(tot)}); print(ex)
