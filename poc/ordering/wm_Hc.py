import random, numpy as np, math, collections
exec(open('wm_big.py').read().split("random.seed(7)\nqq")[0])
random.seed(11)
tot=collections.Counter(); f=collections.Counter(); ex={}; Pc={}
pairs=0
for trial in range(5000):
    N=random.randint(10,20); n=random.randint(4,N//2)
    pos=random.sample(range(N),n); W=tuple(1 if i in pos else 0 for i in range(N))
    p=random.randrange(N)
    if W[p]==W[(p+1)%N]: continue
    W2=list(W); W2[p],W2[(p+1)%N]=W2[(p+1)%N],W2[p]; W2=tuple(W2)
    if not wmaj(W2,W):
        W,W2=W2,W
        if not wmaj(W2,W): continue
    pairs+=1
    k,k2=np.array(runs(W,0)),np.array(runs(W2,0))
    if n not in Pc: Pc[n]=prep(n)
    for r,(Mat,J) in Pc[n].items():
        for c in range(2,n+1,1):
            w=np.array([math.comb(n-2*j,c-2*j) if c>=2*j else 0 for j in J],float)
            if w.sum()==0: continue
            tot[c]+=1
            if not cx_leq(Mat@k2,Mat@k,w): f[c]+=1; ex.setdefault(c,(W2,W,r))
print("pairs",pairs); print({c:(f[c],tot[c]) for c in sorted(tot)}); print(ex)
