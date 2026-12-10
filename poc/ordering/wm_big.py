import random, numpy as np
exec(open('wm_4c.py').read().split("random.seed(7)")[0])
random.seed(7)
qq=(0.02,0.05,0.1,0.3,0.6,0.9)
tot=f=0; ex=[]; Pc={}
for trial in range(4000):
    N=random.randint(14,20); n=random.randint(6,N//2)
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
        for q in qq:
            tot+=1
            if not cx_leq(Mat@k2,Mat@k,q**J): f+=1; len(ex)<4 and ex.append((W2,W,r,q))
print("G_q on sampled WM swap pairs (sparse view, n=6..10):",f,"/",tot,ex)
