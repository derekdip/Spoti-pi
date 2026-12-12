"""Volume of alternating 3-braids / punctured-torus bundles: what survives, and the counterexample.

Needs SnapPy (pip install snappy); scipy only for the 'gueritaud' check.  Words use L (= A = sigma2^{-1}) and R (= B = sigma1).
The bundle T_W is SnapPy's 'b++W' (punctured-torus bundle with monodromy W); the knot/link is the closure of the alternating 3-braid.

  python3 -I volume_moves.py gueritaud      # Gueritaud's angle-structure volume functional reproduces SnapPy volumes
  python3 -I volume_moves.py transfer 13    # moving one letter from a block to a same-letter block >=2 shorter raises vol(T_W)
  python3 -I volume_moves.py split 12       # moving one letter out of a block of length>=2 into the interior of an opposite block of length>=2 raises vol(T_W)
  python3 -I volume_moves.py derived 10     # same moves on the derived (gap) word, for gap values k,k+1 with k=1,2,3
  python3 -I volume_moves.py counter        # high-precision bundle and knot volumes for the counterexamples
  python3 -I volume_moves.py exhaust N      # all transfers/splits at length N, listing failures (first: split N=15, transfer N=16)
  python3 -I volume_moves.py descent N      # every non-terminal word of length N has SOME improving transfer/split (true for N<=18)
Results are recorded in docs/knots-jones-3braids.md.
"""
import itertools, math, collections, sys, warnings
warnings.filterwarnings('ignore')
import snappy
from functools import lru_cache

def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def bal(m,n,a='L',b='R'):
    g=math.gcd(m,n); m2,n2=m//g,n//g
    return canon(''.join(a if math.floor(i*m2/(m2+n2))>math.floor((i-1)*m2/(m2+n2)) else b for i in range(1,m2+n2+1))*g)
@lru_cache(None)
def vol(w): return float(snappy.Manifold('b++'+w).volume())
def blocks(w):
    k=next(i for i in range(len(w)) if w[i]!=w[i-1]); w=w[k:]+w[:k]; out=[]
    for c in w:
        if out and out[-1][0]==c: out[-1][1]+=1
        else: out.append([c,1])
    return out
def word(bl): return ''.join(c*k for c,k in bl)
def transfers(bl):
    for i in range(len(bl)):
        for j in range(len(bl)):
            if i!=j and bl[i][0]==bl[j][0] and bl[i][1]>=bl[j][1]+2:
                b2=[list(x) for x in bl]; b2[i][1]-=1; b2[j][1]+=1; yield (i,j), canon(word(b2))
def splits(bl):
    for i in range(len(bl)):
        if bl[i][1]<2: continue
        for j in range(len(bl)):
            if bl[j][0]==bl[i][0] or bl[j][1]<2: continue
            for cut in range(1,bl[j][1]):
                b2=[list(x) for x in bl]; b2[i][1]-=1
                c,k=b2[j]; b2[j:j+1]=[[c,cut],[bl[i][0],1],[c,k-cut]]
                yield (i,j,cut), canon(word(b2))
def all_words(N,alph='LR'):
    seen=set()
    for t in itertools.product(alph,repeat=N):
        w=canon(''.join(t))
        if w not in seen and len(set(w))==2: seen.add(w); yield w
def move_test(kind,Nmax):
    S=collections.Counter(); gen=transfers if kind=='transfer' else splits
    for N in range(4,Nmax+1):
        for w in all_words(N):
            v=vol(w)
            for _,w2 in gen(blocks(w)): S[vol(w2)>v+1e-9]+=1
        print(N,kind,'raises volume:',dict(S),flush=True)
def lift(D,k): return canon(''.join('L'+'R'*(k if c=='a' else k+1) for c in D))
def derived_test(Mmax):
    for k in (1,2,3):
        S=collections.Counter()
        for M in range(3,Mmax+1):
            for D in all_words(M,'ab'):
                v=vol(lift(D,k)); bl=blocks(D)
                for kind,g in (('transfer',transfers(bl)),('split',splits(bl))):
                    for _,D2 in g: S[(kind,vol(lift(D2,k))>v+1e-9)]+=1
        print('k =',k,dict(S),flush=True)
def knot_vol_hp(W):
    K=snappy.Link(braid_closure=[-2 if c=='L' else 1 for c in W]).exterior()
    for _ in range(60):
        H=K.high_precision()
        if H.solution_type()=='all tetrahedra positively oriented': return H.volume()
        K.randomize()
def counter():
    pairs=[('LRRRRRLRRRRRRLRRRRRLRRRRRR','LRRRRRLRRRRRLRRRRRRLRRRRRR'),            # (4,22): gaps 5,6,5,6 vs 5,5,6,6
           ('LRRRLRRRLRRRRLRRRLRRRLRRRR','LRRRLRRRLRRRLRRRRLRRRLRRRR'),            # (6,20)
           ('LRRRLRRRLRRRLRRRRLRRRLRRRLRRRR','LRRRLRRRLRRRLRRRLRRRRLRRRLRRRR'),    # (7,23) coprime
           ('LRRRLRRRRLRRRRLRRRLRRRRLRRRRLRRRR','LRRRLRRRRLRRRLRRRRLRRRRLRRRRLRRRR')]  # (7,26) coprime
    for C,W in pairs:
        m,n=C.count('L'),C.count('R'); assert canon(C)==bal(m,n)
        bc=snappy.ManifoldHP('b++'+C); bw=snappy.ManifoldHP('b++'+W)
        assert 'positively' in bc.solution_type() and 'positively' in bw.solution_type()
        print((m,n),'balanced loses: bundle %.3e, knot %.3e' % (float(bw.volume()-bc.volume()), float(knot_vol_hp(W)-knot_vol_hp(C))))
def gueritaud():
    import numpy as np
    from scipy.optimize import minimize
    def Lob(x): k=np.arange(1,2000); return 0.5*np.sum(np.sin(2*k*x)/k**2)
    def angles(w,W):
        out=[]
        for i in range(len(W)):
            a,b,c=w[i-1],w[i],w[(i+1)%len(W)]
            x,y=(a+c,2*b-a-c) if W[i-1]==W[i] else (a+b-c,b+c-a)
            out.append((x,y,math.pi-2*b))
        return out
    for W in ['LR','LLR','LLRR','LRLRR','LLLRLR','LRRLRRR','LLRLRRRLR']:
        cons=[{'type':'ineq','fun':(lambda w,i=i,j=j: angles(w,W)[i][j])} for i in range(len(W)) for j in range(3)]
        r=minimize(lambda w:-sum(Lob(x)+Lob(y)+Lob(z) for x,y,z in angles(w,W)),np.full(len(W),math.pi/3),
                   constraints=cons,method='SLSQP',options={'ftol':1e-14,'maxiter':1000})
        print(W,'max of functional %.6f   SnapPy %.6f' % (-r.fun, vol(W)))
def exhaust(N):
    S=collections.Counter(); bad=[]
    for w in all_words(N):
        v=vol(w); bl=blocks(w)
        for kind,gen in (('transfer',transfers),('split',splits)):
            for key,w2 in gen(bl):
                d=vol(w2)-v; S[(kind,d>1e-9)]+=1
                if d<=1e-9: bad.append((round(d,6),kind,[c+str(k) for c,k in bl],key,w2))
    print(N,dict(S)); [print(' ',b) for b in sorted(bad)[:4]]
def terminal(bl):
    m=sum(k for c,k in bl if c=='L'); n=sum(k for c,k in bl if c=='R'); mino='L' if m<=n else 'R'
    if any(c==mino and k>1 for c,k in bl): return False
    maj=[k for c,k in bl if c!=mino]; return max(maj)-min(maj)<=1
def descent(N):
    S=collections.Counter()
    for w in all_words(N):
        bl=blocks(w)
        if terminal(bl): continue
        v=vol(w); S[any(vol(w2)>v+1e-9 for g in (transfers,splits) for _,w2 in g(bl))]+=1
    print(N,'non-terminal words with an improving move:',dict(S))
if __name__=='__main__':
    a=sys.argv[1]
    if a in ('transfer','split'): move_test(a,int(sys.argv[2]))
    elif a=='derived': derived_test(int(sys.argv[2]))
    elif a=='counter': counter()
    elif a=='gueritaud': gueritaud()
    elif a=='exhaust': exhaust(int(sys.argv[2]))
    elif a=='descent': descent(int(sys.argv[2]))
