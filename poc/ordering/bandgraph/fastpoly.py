# integer polynomial 2x2 matrices: poly = list of ints (coeff of q^i)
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
