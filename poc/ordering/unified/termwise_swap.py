import sympy as sp, itertools, random
from collections import Counter
x,y,T=sp.symbols('x y T')
A=sp.Matrix([[1,0],[T,x]]); B=sp.Matrix([[1,1],[0,y]])
def trk(k):
    M=sp.eye(2)
    for ki in k: M=M*A**ki*B
    return sp.Poly(sp.expand(M.trace()),T)
cnt=Counter(); ex=[]
random.seed(3)
pts=[(random.random(),random.random()) for _ in range(200)]+[(a,b) for a in (0.001,0.5,0.999) for b in (0.001,0.5,0.999)]
for n in range(2,7):
  for m in range(1,9 if n<6 else 7):
    for k in itertools.product(range(m+1),repeat=n):
        if sum(k)!=m or k[0]==0: continue
        D=[sum(k[(-t)%n]-k[(1+t)%n] for t in range(ss)) for ss in range(1,n)]
        if min(D)<1: continue
        kp=list(k); kp[0]-=1; kp[1%n]+=1
        a=trk(k); b=trk(kp)
        deg=max(a.degree(),b.degree())
        for j in range(1,deg+1):
            dj=sp.expand(b.coeff_monomial(T**j)-a.coeff_monomial(T**j))
            if dj==0: cnt['0']+=1; continue
            f=sp.lambdify((x,y),dj)
            mn=min(f(p,q) for p,q in pts)
            # divisibility by (1-x)(1-y) and coefficient sign
            q,r=sp.div(dj,sp.expand((1-x)*(1-y)),x,y)
            tag=('fpos' if mn>=-1e-12 else 'fNEG', 'div' if r==0 else 'nodiv', 'cpos' if r==0 and min(sp.Poly(q,x,y).coeffs())>=0 else '-')
            cnt[tag]+=1
            if mn<-1e-12 and len(ex)<4: ex.append((k,j,sp.factor(dj)))
print(cnt); print(ex)
