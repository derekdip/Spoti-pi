import random, numpy as np, math, collections
exec(open('wm_Hc.py').read().split("random.seed(11)")[0])
random.seed(13); Pc={}
def tails(vals,T): return float(np.maximum(vals-T,0).sum())
worst=collections.defaultdict(float); zero_bad=0; cnt=0; ex=None
for trial in range(6000):
    N=random.randint(10,20); n=random.randint(4,N//2)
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
        K1,K2=Mat@k,Mat@k2
        for T in range(int(K1.max())+1):
            dw=tails(K2[J==1],T)-tails(K1[J==1],T); d2=tails(K2[J==2],T)-tails(K1[J==2],T)
            cnt+=1
            if d2>1e-9:
                if dw>-1e-9: zero_bad+=1
                else:
                    ratio=d2/(-dw)
                    if ratio>worst[n]: worst[n]=ratio; 
                    if ratio>worst.get('all',0): worst['all']=ratio; ex=(W2,W,r,T,d2,dw)
print("threshold checks",cnt,"cases with 2-arc loss but no window gain:",zero_bad)
print({k:(round(v,3), math.comb(k-2,2) if isinstance(k,int) else None) for k,v in sorted(worst.items(),key=str)}); print(ex)
