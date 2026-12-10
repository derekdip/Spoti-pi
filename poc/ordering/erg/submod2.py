import numpy as np, math, random, sys
exec(open('submod.py').read().split('viol=0')[0])
random.seed(int(sys.argv[1])); viol=0; tot=0; worst=-1e9; ex=None
for t in range(int(sys.argv[2])):
    lam=1+10**random.uniform(-2,0.7); p=10**random.uniform(-1.5,1.5); mu=random.choice([random.uniform(-30,0),random.uniform(3.5,3.9999),random.uniform(0,4)])
    A,B=pair(lam,p,mu)
    N=random.randint(3,40); m=random.randint(1,N-1)
    def rw():
        pos=set(random.sample(range(N),m)); return [1 if i in pos else 0 for i in range(N)]
    w1,w2=rw(),rw(); h1,h2=h_of(w1),h_of(w2)
    if random.random()<0.5:   # use a cyclic translate of w1 as w2 (Aubry setting)
        k=random.randint(1,N-1); w2=w1[k:]+w1[:k]; h2=h_of(w2)
    lo,hi=np.minimum(h1,h2),np.maximum(h1,h2)
    T=[trw(A,B,w) for w in (w_of(lo),w_of(hi),w1,w2)]
    if min(T)<=0: continue
    d=(math.log(T[0])+math.log(T[1])-math.log(T[2])-math.log(T[3]))
    rel=d/ (abs(math.log(T[2]))+1); tot+=1
    if rel>worst: worst=rel; ex=(lam,p,mu,w1,w2)
    if rel>1e-9: viol+=1
print("tests",tot,"violations",viol,"max normalized d",worst); print(ex if viol else "")
