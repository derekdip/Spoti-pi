# Verify: coefficient of s^L in tr( prod_i diag(z_i,1) * [[1+s,s],[1,1]] ) equals
#   e_L(z) = sum_{M subset of bonds,|M|=L} prod_{segments} sum_{nonempty suffix R} prod_{i in R} z_i
# then test: balanced k minimizes e_L for z_i = t*rho^{k_i}.
import itertools, numpy as np, sympy as sp
def e_formula(z,L):
    n=len(z); tot=0
    for M in itertools.combinations(range(n),L):   # bond b sits after site b
        if L==0: continue
        prod=1
        for idx in range(L):
            start=(M[idx-1]+1)%n; end=M[idx]  # segment sites start..end (cyclic), end is left site of marked bond
            seg=[(start+t)%n for t in range(((end-start)%n)+1)]
            g=0; suf=1
            for i in reversed(seg): suf*=z[i]; g+=suf
            prod*=g
        tot+=prod
    return tot
s=sp.symbols('s')
def coeffs_direct(z):
    M=sp.eye(2)
    for zi in z: M=M*sp.diag(zi,1)*sp.Matrix([[1+s,s],[1,1]])
    return sp.Poly(sp.expand(M.trace()),s).all_coeffs()[::-1]
z=[sp.Rational(3,2),sp.Rational(1,3),2,sp.Rational(5,7),1]
cd=coeffs_direct(z)
print("check n=5:",[ (sp.nsimplify(cd[L]) , e_formula(z,L)) for L in range(1,6)])
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
tot=bad=0; ex=[]
for n in range(3,10):
    for m in range(1,12):
        if n+m>15: continue
        C=mech(m,n)
        for k in comps(m,n):
            for rho in (0.3,0.8,1.2,3.0,10.0):
                for t in (0.1,1.0,7.0):
                    zk=[t*rho**x for x in k]; zC=[t*rho**x for x in C]
                    for L in range(1,n):
                        a,b=e_formula(zk,L),e_formula(zC,L); tot+=1
                        if a<b*(1-1e-11): bad+=1; len(ex)<5 and ex.append((k,rho,t,L,a,b))
print("segment inequality checks",tot,"failures",bad); [print(e) for e in ex]
