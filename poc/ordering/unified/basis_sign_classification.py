import numpy as np
from collections import Counter
rng=np.random.default_rng(0)
def rand_hyp():
    while True:
        M=rng.normal(size=(2,2)); M/=np.sqrt(abs(np.linalg.det(M)))
        if np.linalg.det(M)>0 and np.trace(M)>2.05: return M
def eig(M):
    w,v=np.linalg.eig(M); o=np.argsort(-w.real); return w.real[o],v.real[:,o]
cnt=Counter()
for _ in range(20000):
    A=rand_hyp(); B=rand_hyp()
    mu=np.trace(A)**2+np.trace(B)**2+np.trace(A@B)**2-np.trace(A)*np.trace(B)*np.trace(A@B)
    if abs(mu-4)<1e-3: continue
    if mu<4: cls='cross'
    else: cls='copar' if np.trace(A@B)>np.trace(A)*np.trace(B)/2 else 'anti'
    wa,va=eig(A); wb,vb=eig(B)
    goods=[]
    for ia in (0,1):
        for ib in (0,1):
            P=np.column_stack([vb[:,ib],va[:,ia]])
            Ai=np.linalg.inv(P)@A@P; Bi=np.linalg.inv(P)@B@P
            S=Ai[1,0]*Bi[0,1]
            goods.append((ia,ib,S>0))
    cnt[(cls,tuple(g[2] for g in goods))]+=1
for k,v in sorted(cnt.items()): print(k,v)
