import numpy as np, itertools
rng=np.random.default_rng(12)
def G(a,B):
    A=np.diag(a); B2=B@B; B3=B2@B
    return np.trace(A@B2@A@B@A@B3)-np.trace(np.linalg.matrix_power(A@B2,3))
alph=[al for al in itertools.product(range(4),repeat=3) if sum(al)==3]
pts=[np.array(p,float) for p in itertools.product([1,2,3,4],repeat=3)]
V=np.array([[np.prod(p**np.array(al)) for al in alph] for p in pts])
neg={al:0 for al in alph}; worst={al:0 for al in alph}; n=0
for t in range(50000):
    X=rng.normal(size=(3,3))*rng.uniform(0.1,1,(3,3)); B=X@X.T
    if B[0,1]*B[1,2]*B[2,0]<0: continue
    B/=np.trace(B); n+=1
    c=np.linalg.lstsq(V,np.array([G(p,B) for p in pts]),rcond=None)[0]
    for al,ci in zip(alph,c):
        if ci<-1e-12: neg[al]+=1
        worst[al]=min(worst[al],ci)
print("n",n)
for al in alph: print(al,neg[al],"%.3g"%worst[al])
