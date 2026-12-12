"""Bridge: q-traces of fences = Jones polynomials of closed alternating 3-braids.

Dictionary: A -> sigma2^{-1}, B -> sigma1 (so every word gives an alternating 3-braid).
Claim 1 (identity):  q^m * tr Burau(W)(t) |_{t=-q}  =  tr_q(W)  (reduced Burau, m = #A).
   Checked symbolically for every word of length <= 8.
Claim 2 (Jones' formula, Jones 1987):  V(closure) = (-sqrt t)^{#B-#A} (t + 1/t + tr Burau(W)).
   Checked against known values (trefoil, T(3,4), unknot, figure-eight).
Consequence: within a class (m,n) the Jones polynomials differ only through tr_q, so
   q-Christoffel dominance  <=>  every |Jones coefficient| of the balanced braid is >= that of any other.
Claim 3 (computed): that equivalence holds word by word for N=m+n <= 14 (no exceptions), and the
   determinant |V(-1)| of the balanced braid is strictly the largest in every class.
Run:  python3 -I jones_3braids.py
"""
import itertools, math, collections
import sympy as sp

# ---------- integer q-trace (fence rank polynomial) ----------
def pmul(a,b):
    r=collections.Counter()
    for i,x in a.items():
        for j,y in b.items(): r[i+j]+=x*y
    return r
def padd(a,b):
    r=collections.Counter(a)
    for k,v in b.items(): r[k]+=v
    return r
LQ=[[{1:1},{}],[{1:1},{0:1}]]; RQ=[[{1:1},{0:1}],[{},{0:1}]]
def mm(X,Y): return [[padd(pmul(X[i][0],Y[0][j]),pmul(X[i][1],Y[1][j])) for j in range(2)] for i in range(2)]
def trq(W):
    M=[[{0:1},{}],[{},{0:1}]]
    for c in W: M=mm(M,LQ if c=='A' else RQ)
    return {k:v for k,v in padd(M[0][0],M[1][1]).items() if v}
def jones_core(W):
    """t+1/t+trBurau(W), as {power of t: coeff}; the omitted factor (-sqrt t)^e is common to the class."""
    m=W.count('A'); d=collections.Counter({1:1,-1:1})
    for k,v in trq(W).items(): d[k-m]+=v*(-1)**(k+m)
    return {k:v for k,v in d.items() if v}

def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christoffel(m,n): return canon(''.join('A' if math.floor(k*m/(m+n))>math.floor((k-1)*m/(m+n)) else 'B' for k in range(1,m+n+1)))
def balanced(m,n): g=math.gcd(m,n); return canon(christoffel(m//g,n//g)*g)
def necklaces(m,n):
    out=set()
    for pos in itertools.combinations(range(m+n),m):
        w=['B']*(m+n)
        for p in pos: w[p]='A'
        out.add(canon(''.join(w)))
    return out

def claim1_2():
    t,q,s=sp.symbols('t q s',positive=True)
    S1=sp.Matrix([[-t,1],[0,1]]); S2=sp.Matrix([[1,0],[t,-t]]); S2i=S2.inv()
    gen={'1':S1,'2':S2,'i':S2i}
    def tb(word):
        M=sp.eye(2)
        for c in word: M=M*gen[c]
        return sp.simplify(M.trace())
    def V(word,e): return sp.expand(sp.simplify(((-s)**e*(t+1/t+tb(word))).subs(t,s**2)))
    known=[('1212',4,s**2+s**6-s**8),('121212121',None,None),('12',2,sp.Integer(1)),('1i1i',0,s**-4-s**-2+1-s**2+s**4)]
    ok2=True
    for w,e,val in known:
        if val is None: continue
        ok2 &= sp.simplify(V(w,e)-val)==0
    ok2 &= sp.simplify(V('12'*4,8)-(s**6+s**10-s**16))==0   # T(3,4)
    ok1=True; cnt=0
    for N in range(1,9):
        for w in itertools.product('AB',repeat=N):
            W=''.join(w); m=W.count('A')
            lhs=sp.expand(sp.cancel((q**m*tb(''.join('i' if c=='A' else '1' for c in W))).subs(t,-q)))
            rhs=sum(v*q**k for k,v in trq(W).items())
            ok1 &= sp.expand(lhs-rhs)==0; cnt+=1
    print(f'Claim 1 (identity, {cnt} words up to length 8):', ok1)
    print('Claim 2 (Jones formula on trefoil, T(3,4), unknot, figure-eight):', ok2)

def claim3(Nmax=14):
    S=collections.Counter(); fails=[]
    for N in range(4,Nmax+1):
        for m in range(2,N-1):
            n=N-m; C=balanced(m,n); PC=trq(C); VC=jones_core(C); g=math.gcd(m,n)
            detC=sum(abs(v) for v in VC.values())
            for w in necklaces(m,n):
                if w==C: continue
                PW=trq(w); VW=jones_core(w)
                tq=all(PC.get(k,0)>=v for k,v in PW.items())
                jd=all(abs(VC.get(k,0))>=abs(v) for k,v in VW.items())
                S[('gcd=1' if g==1 else 'gcd>1','jones dominated' if jd else 'jones NOT dominated')]+=1
                S[('equivalent to tr_q dominance', tq==jd)]+=1
                S[('det strictly max', detC>sum(abs(v) for v in VW.values()))]+=1
                if not jd: fails.append(((m,n),C,w))
    for k,v in sorted(S.items(),key=str): print(' ',k,v)
    print('  gcd>1 failures (all are tr_q failures):', fails[:6], '...' if len(fails)>6 else '')

if __name__=='__main__':
    claim1_2(); claim3()
