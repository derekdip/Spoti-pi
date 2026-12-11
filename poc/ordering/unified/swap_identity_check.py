import sympy as sp, itertools, sys
from collections import Counter
x,y,S=sp.symbols('x y S')
R=sp.ZZ[S,x,y]
def P(e): return R.from_sympy(sp.sympify(e))
A=[[P(x),P(0)],[P(1),P(1)]]; B=[[P(1),P(S)],[P(0),P(y)]]
def mul(U,V): return [[U[i][0]*V[0][j]+U[i][1]*V[1][j] for j in range(2)] for i in range(2)]
I=[[P(1),P(0)],[P(0),P(1)]]
Apow=[I]
for i in range(15): Apow.append(mul(Apow[-1],A))
def tr(k):
    M=I
    for ki in k: M=mul(M,mul(Apow[ki],B))
    return M[0][0]+M[1][1]
den=P(S*(S-(1-x)*(1-y)))
nmax,mmax=int(sys.argv[1]),int(sys.argv[2])
cnt=Counter()
for n in range(2,nmax+1):
  for m in range(1,mmax+1):
    for k in itertools.product(range(m+1),repeat=n):
        if sum(k)!=m or k[0]==0: continue
        if any(k[(-t)%n]<0 for t in range(n)): pass
        D=[sum(k[(-t)%n]-k[(1+t)%n] for t in range(ss)) for ss in range(1,n)]
        if min(D)<1: continue
        kp=list(k); kp[0]-=1; kp[1%n]+=1
        d=tr(kp)-tr(k)
        if d==0: cnt['zero']+=1; continue
        q,r=divmod(d,den)
        if r!=0: cnt['nodiv']+=1; print('nodiv',k); continue
        ok=all(c>=0 for c in q.coeffs()) if hasattr(q,'coeffs') else all(c>=0 for c in R.to_sympy(q).as_poly(S,x,y).coeffs())
        cnt['pos' if ok else 'NEG']+=1
        if not ok: print('NEG',k)
print(nmax,mmax,cnt)
