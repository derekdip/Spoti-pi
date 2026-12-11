import sympy as sp, itertools, random
from collections import Counter
x,y,S=sp.symbols('x y S')
L={'A':sp.Matrix([[x,0],[1,1]]),'B':sp.Matrix([[1,S],[0,y]])}
K=L['A']*L['B']-L['B']*L['A']; c=(1-x)*(1-y)
def prod(w):
    M=sp.eye(2)
    for ch in w: M=M*L[ch]
    return M
def Q(w):
    return sp.cancel(sp.expand(-(K*prod(w)).trace())/((S-c)*S))
def pos(e):
    e=sp.expand(e)
    if e==0: return 'zero'
    p=sp.Poly(e,S,x,y); return 'pos' if min(p.coeffs())>=0 else 'NEG'
det={'A':x,'B':y}
def frame(seq):
    # seq of pair types with choice -> U,V
    pass
# balanced sequences up to length 4 with concrete letters
def balanced_seqs(s):
    out=[]
    for seq in itertools.product('gbE',repeat=s):
        h=0; ok=True
        for t in seq:
            h+={'g':1,'b':-1,'E':0}[t]
            if h<0: ok=False
        if ok and h==0 and 'g' in seq: out.append(seq)
    return out
types={'E':[('A','A'),('B','B')],'g':[('B','A')],'b':[('A','B')]}
Zs=['','A','B','AB','BA','AAB','ABB','BBA','BAA','AABB','ABAB','BABA','BBAA','ABBA','BAAB','AAAB','BBBA','ABA','BAB']
cnt=Counter(); bad=[]
for s in [2,3,4]:
  for seq in balanced_seqs(s):
    for ch in itertools.product(*[types[t] for t in seq]):
        U=''.join(p[0] for p in ch); V=''.join(p[1] for p in ch)
        dU=sp.Mul(*[det[a] for a in U])
        for Z in Zs:
            r=pos(Q(U+Z+V[::-1])-dU*Q(Z)); cnt[r]+=1
            if r=='NEG' and len(bad)<6: bad.append((''.join(seq),U,V,Z))
print(cnt); print(bad)
