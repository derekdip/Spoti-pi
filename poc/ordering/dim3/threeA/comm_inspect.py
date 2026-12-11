import numpy as np, collections
from scipy.optimize import linprog
exec(open('comm.py').read().split('for q in')[0].replace("int(sys.argv[1]) if len(sys.argv)>1 else 8","11"))
stats=collections.Counter(); negw=0; tot=0
for q in (2,3,4):
  for t in range(800):
    d=rng.integers(3,6); A,B=classa(d,rng.uniform(.5,4))
    E=mpow(B,q/2); C=E@A-A@E; W=C@C.T; Z=(W@A+A@W)/2
    ev,V=np.linalg.eigh(E); o=np.argsort(-ev); ev=ev[o]; V=V[:,o]; V=V*np.sign(V.sum(0))
    w=np.einsum('aj,ab,bj->j',V,Z,V); w/=np.abs(w).max()
    tot+=1
    if (w<-1e-12).any(): negw+=1
    else: continue
    iu=np.triu_indices(d); Aub=-np.array([V[a]*V[b] for a,b in zip(*iu)])
    res=linprog(w,A_ub=Aub,b_ub=np.zeros(len(Aub)),A_eq=np.ones((1,d)),b_eq=[1],bounds=[(0,None)]*d,method='highs')
    supp=tuple(np.nonzero(res.x>1e-9)[0]); act=sum(res.slack<1e-10)
    stats[(d,supp,int(np.argmin(w)))]+=1
print("pairs with some w_j<0:",negw,"/",tot)
for k,v in stats.most_common(15): print(k,v)
