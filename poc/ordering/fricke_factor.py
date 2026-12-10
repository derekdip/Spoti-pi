import sympy as sp, itertools
x,y,z=sp.symbols('x y z')
# Fricke trace polynomial of cyclic word via recursion on (trace of words) using sympy matrices with param
s=sp.symbols('s')
A=sp.Matrix([[x,-1],[1,0]]); B=sp.Matrix([[0,s],[-1/s,y]])
zz=sp.simplify((A*B).trace())  # = s+1/s
def trp(w):
    M=sp.eye(2)
    for c in w: M=M*(A if c=='a' else B)
    t=sp.expand(sp.simplify(M.trace()))
    # express in x,y,z: t is Laurent poly in s symmetric -> substitute via elimination
    return t
def to_xyz(t):
    # t symmetric Laurent in s: rewrite with z = s+1/s
    t=sp.expand(t); res=0
    num=sp.Poly(sp.expand(t*s**40),s)
    # iterative: highest power s^k (k>0) -> coefficient * T_k(z) style
    t2=sp.expand(t); out=0
    while True:
        p=sp.Poly(sp.expand(t2*s**60),s); deg=p.degree()-60
        if deg<=0: out+=sp.expand(t2); break
        c=p.LC(); 
        # s^deg + s^-deg = poly in z ; use (s+1/s)^deg expansion
        term=sp.expand(c*(s+1/s)**deg)
        t2=sp.expand(t2-term); out+=c*z**deg
    return sp.expand(out)
def christ(m,n):
    N=m+n; return ''.join('b' if ((k+1)*n)//N-(k*n)//N else 'a' for k in range(N))
def necklaces(m,n):
    seen=set()
    for pos in itertools.combinations(range(m+n),n):
        w=['a']*(m+n)
        for p in pos: w[p]='b'
        w=''.join(w); r=min(w[i:]+w[:i] for i in range(len(w)))
        if r not in seen: seen.add(r); yield r
mu4=x**2+y**2+z**2-x*y*z-4
if __name__=="__main__":
  for m,n in [(2,2),(3,2),(4,2),(3,3),(4,3),(5,3),(5,2),(4,4)]:
     c=christ(m,n); tc=to_xyz(trp(c))
     for w in necklaces(m,n):
         d=sp.factor(to_xyz(trp(w))-tc)
         if d==0: continue
         q,r=sp.div(sp.Poly(d,x,y,z),sp.Poly(mu4,x,y,z))
         print(m,n,w,"divisible" if r.is_zero else "NOT divisible", "  quotient:",sp.factor(q.as_expr()) if r.is_zero else d)
