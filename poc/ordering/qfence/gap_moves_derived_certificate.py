"""Derived-level gap moves: finite certificate checks (verification, not a proof for all gaps).

For a Christoffel pair (X, Y) with |X|, |Y| >= 2, a separator letter U in {X, Y} and gap letter V,
a cyclic word  U V^a U V^b U P  (P = rest, a word in U, V, possibly empty) changes under the move
(a, b) -> (a-1, b+1) by  Delta = tr(E P),  E = M(U V^{a-1} U V^{b+1} U) - M(U V^a U V^b U).
If P is empty, Delta = tr E.  Otherwise P = f P'' l with f in {U[0], V[0]}, l in {U[-1], V[-1]} single
letters and P'' a product of L, R (entries in N[q], positive diagonal), so
Delta = tr((l E f) P'') is in N[q] minus {0} as soon as l E f has entries in N[q] and a nonzero diagonal entry.
A cyclic word over {X, Y} is also one over a simultaneous rotation (x, y) of the pair, so we may
pick any such rotation. We check: for every pair up to tree depth D, both separators,
some rotation passes for all 2 <= a <= AMAX, 0 <= b <= a-2.
Also checks S*h_k(Y) in N[q] (S = 1-q+q^2, h_k = tr Sym^k), the input for minority count 2.
"""
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def psub(a,b): return padd(a,[-x for x in b])
def pmul(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def mmul(M,N): return [[padd(pmul(M[i][0],N[0][j]),pmul(M[i][1],N[1][j])) for j in range(2)] for i in range(2)]
def msub(M,N): return [[psub(M[i][j],N[i][j]) for j in range(2)] for i in range(2)]
I2=[[[1],[]],[[],[1]]]
Lm=[[[0,1],[]],[[0,1],[1]]]; Rm=[[[0,1],[1]],[[],[1]]]
_c={}
def mat(w):
    if w in _c: return _c[w]
    M=I2
    for c in w: M=mmul(M, Lm if c=='A' else Rm)
    _c[w]=M; return M
def nn(p): return all(x>=0 for x in p)
def nz(p): return any(x!=0 for x in p)
def tr(M): return padd(M[0][0],M[1][1])
def gw(X,Y,g): return ''.join(X+Y*x for x in g)
import sys
D=int(sys.argv[1]) if len(sys.argv)>1 else 4; AMAX=int(sys.argv[2]) if len(sys.argv)>2 else 9
pairs=[('A','B')]; frontier=[('A','B')]
for d in range(D):
    nf=[]
    for X,Y in frontier: nf+= [(X,X+Y),(X+Y,Y)]
    pairs+=nf; frontier=nf
M={'A':Lm,'B':Rm}
def allnn(F): return all(nn(F[i][j]) for i in range(2) for j in range(2))
def conjugates(X,Y):
    out=[(X,Y)]; x,y=X,Y
    while x[0]==y[0] and len(x)>1 and len(y)>1:
        x,y=x[1:]+x[0],y[1:]+y[0]; out.append((x,y))
    x,y=X,Y
    while x[-1]==y[-1] and len(x)>1 and len(y)>1:
        x,y=x[-1]+x[:-1],y[-1]+y[:-1]; out.append((x,y))
    return out
def crude_ok(U,V):
    for a in range(2,AMAX+1):
      for b in range(0,a-1):
        E=msub(mat(gw(U,V,(a-1,b+1))+U),mat(gw(U,V,(a,b))+U))
        t=tr(E)
        if not(nn(t) and nz(t)): return False
        for f in {U[0],V[0]}:
          for l in {U[-1],V[-1]}:
            F=mmul(mmul(M[l],E),M[f])
            if not allnn(F): return False
            if not (nz(F[0][0]) or nz(F[1][1])): return False   # strictness: P'' has positive diagonal
    return True
tot=good=0
for X,Y in pairs[1:]:
  if len(X)==1 or len(Y)==1: continue
  for sep in (0,1):
    tot+=1
    for (x,y) in conjugates(X,Y):
      U,V=(x,y) if sep==0 else (y,x)
      if crude_ok(U,V): good+=1; break
    else: print('NO certificate', X, Y, sep, flush=True)
print(f'depth<={D}, gaps<={AMAX}: {good}/{tot} separator cases certified',flush=True)
# minority-count-2 input: S * h_k(Y) in N[q]
S=[1,-1,1]; letters={'A','B'}; fr=[('A','B')]
for d in range(D+1):
    nf=[]
    for X,Y in fr: nf+=[(X,X+Y),(X+Y,Y)]; letters.add(X+Y)
    fr=nf
nbad=0; nchk=0
for w in letters:
    t=tr(mat(w)); dt=[0]*len(w)+[1]; h=[[1],t]
    for k in range(2,10): h.append(psub(pmul(t,h[-1]),pmul(dt,h[-2])))
    for k in range(1,10):
        nchk+=1; nbad+= (not nn(pmul(S,h[k])))
print(f'S*h_k(Y) in N[q]: {nchk-nbad}/{nchk} (letters up to depth {D+1}, 1<=k<=9)')
