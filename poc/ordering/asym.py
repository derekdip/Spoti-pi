import numpy as np, itertools
rng=np.random.default_rng(3)
worst=0; worst_ex=None; tot=0
for trial in range(3000):
    a=rng.uniform(.01,2); b=rng.uniform(.01,2); phi=rng.uniform(.005,1.55); lam=np.exp(a)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    L=rng.integers(1,9); D=rng.integers(1,6); c=rng.integers(0,D+1,size=L)
    if c.max()==c.min(): continue
    W=B.copy()
    for ci in c: W=W@np.diag([lam**ci,lam**-ci])@B
    al=np.log(W[0,1]/W[1,0])/a; tot+=1
    ratio=abs(al)/(c.max()-c.min())
    if ratio>worst: worst=ratio; worst_ex=(list(c),round(a,3),round(b,3),round(phi,3),al)
print("words",tot,"max |alpha|/(max c - min c) =",worst); print(worst_ex)
