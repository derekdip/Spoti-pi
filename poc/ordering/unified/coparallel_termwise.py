import sympy as sp, itertools, random
from fractions import Fraction as F
t=sp.symbols('t')
def words(m,n):
    N=m+n; seen=set(); out=[]
    for pos in itertools.combinations(range(N),m):
        w=['B']*N
        for p in pos: w[p]='A'
        s=''.join(w); c=min(s[i:]+s[:i] for i in range(N))
        if c not in seen: seen.add(c); out.append(c)
    return out
def balanced(s):
    N=len(s); ss=s+s
    for L in range(1,N):
        cs={ss[i:i+L].count('A') for i in range(N)}
        if max(cs)-min(cs)>1: return False
    return True
def coeffs(s,lam,kap):
    A=sp.Matrix([[lam,0],[t,1/lam]]); B=sp.Matrix([[kap,1],[0,1/kap]])
    M=sp.eye(2)
    for ch in s: M=M*(A if ch=='A' else B)
    return sp.Poly(sp.expand(M.trace()),t).all_coeffs()[::-1]
bad=0;tot=0
for (m,n) in [(2,2),(3,2),(3,3),(4,3),(5,3),(4,4),(5,4),(6,4),(5,5),(7,3),(6,5)]:
  for trial in range(3):
    lam=sp.Rational(random.randint(11,40),10); kap=sp.Rational(random.randint(11,40),10)
    W=words(m,n); C=[coeffs(s,lam,kap) for s in W]
    L=max(len(c) for c in C); C=[c+[0]*(L-len(c)) for c in C]
    bi=[i for i,s in enumerate(W) if balanced(s)]
    assert len(bi)==1
    b=bi[0]
    for j in range(L):
        mx=max(c[j] for c in C)
        tot+=1
        if C[b][j]<mx:
            bad+=1; print('fail',m,n,j,lam,kap,W[b],float(C[b][j]),float(mx),W[max(range(len(W)),key=lambda i:C[i][j])])
print(bad,tot)
