"""Arc-labelled (3-variable) ordering: helpers, plus a search for dominating local steps.
Usage: python3 -I arc_labelled_steps.py   (class of (5,11) with C's arc counts)
"""
import os
_here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here,"principal_coefficient_ordering.py")).read().split("perms=")[0])
import collections
def labels(w):
    lab=[0]
    for c in w[:-1]: lab.append((lab[-1]+(1 if c=='A' else -1))%3)
    return lab
def counts(w): return tuple(sorted(collections.Counter(labels(w))[i] for i in range(3)))
import itertools
perms=list(itertools.permutations(range(3)))
def permute(P,p): return {tuple(k[p[i]] for i in range(3)):v for k,v in P.items()}
def key(P): return tuple(sorted(P.items()))
def ge(A,B):  # A >= B up to relabel, strictly
    for p in perms:
        Bp=permute(B,p); D=padd(A,{k:-v for k,v in Bp.items()})
        if D and all(v>=0 for v in D.values()): return True
    return False
def swaps(w):
    N=len(w); out=set()
    for i in range(N):
        j=(i+1)%N
        if w[i]!=w[j]:
            l=list(w); l[i],l[j]=l[j],l[i]; out.add(canon(''.join(l)))
    return out
m,n=5,11
C=canon(christoffel(m,n)); cc=counts(C)
cls=[w for w in words(m,n) if counts(w)==cc]
Fs={w:F(w) for w in cls}
# double-swap neighbours within the class
nb={}
for w in cls:
    s=set()
    for u in swaps(w):
        for v in swaps(u):
            if v!=w and v in Fs: s.add(v)
    nb[w]=s
up={w:[v for v in nb[w] if ge(Fs[v],Fs[w])] for w in cls}
stuck=[w for w in cls if w!=C and not up[w]]
print('class size',len(cls),'words with a dominating double-swap neighbour:',sum(1 for w in cls if w!=C and up[w]),'stuck:',len(stuck))
# reachability to C via dominating steps
reach={C}; changed=True
while changed:
    changed=False
    for w in cls:
        if w not in reach and any(v in reach for v in up[w]): reach.add(w); changed=True
print('reach C by dominating double swaps:',len(reach),'of',len(cls))
for w in stuck[:5]: print('stuck',w, 'gaps', [len(x) for x in (w[w.index('A'):]+w[:w.index('A')]).split('A')[1:]])
def kswap(w,k):
    fr={w}
    for _ in range(k): fr=set().union(*[swaps(u) for u in fr])
    return fr
for k in (3,4):
    for w in cls:
        if w!=C:
            up[w]=list(set(up[w])|{v for v in kswap(w,k) if v in Fs and v!=w and ge(Fs[v],Fs[w])})
    reach={C}; changed=True
    while changed:
        changed=False
        for w in cls:
            if w not in reach and any(v in reach for v in up[w]): reach.add(w); changed=True
    print(f'with up to {k} swaps per step: reach C from',len(reach),'of',len(cls), ' words with no dominating step:',sum(1 for w in cls if w!=C and not up[w]))
