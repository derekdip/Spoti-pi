"""LP certificate for the three-A case (class a), words A B^a A B^b A B^c with a+b+c=n.
Variables y(l)=log tr, l = sorted triple (F is S3-symmetric).  Valid rows:
  J : log-convexity in the A-run vector (class a: tr = sum over walks of W*prod alpha^r), 2- and 3-point means;
  RP: tr(XLYR)^2 <= tr(XLY Lbar) tr(X Rbar Y R), cuts at letters or gaps, all-integer three-A outcomes;
  E : endpoint rows  y(c,c,q) >= y(c,h,h)  and  y(c,p,c) >= y(c,h,h)  (h integer), valid for all PD.
Target: y(l) >= y(balanced).  LP min of y(l)-y(bal); 0 => certified, unbounded => not."""
import itertools, numpy as np, sys
from scipy.optimize import linprog
def canon(l): return tuple(sorted(l))
def runs_to_triple(r):            # A-run vector over n B-slots (cyclic) -> gaps between A's
    n=len(r); pos=[]
    for i,k in enumerate(r): pos+= [i]*k
    g=[(pos[(j+1)%3]-pos[j])%n for j in range(3)]
    if sum(g)==0: g=[0,0,n]
    elif sum(g)!=n: g=[x if x else 0 for x in g]; g[g.index(max(g))]+= n-sum(g)
    return canon(g)
def word(l): return 'A'+'B'*l[0]+'A'+'B'*l[1]+'A'+'B'*l[2]
def triple_of_word(w):
    i=w.index('A'); w=w[i:]+w[:i]; parts=w.split('A')[1:]
    return canon([len(x) for x in parts]) if len(parts)==3 else None
def build(n,use_E=True,use_J=True,use_RP=True):
    trip=sorted({canon((a,b,n-a-b)) for a in range(n+1) for b in range(n+1-a)}); idx={t:i for i,t in enumerate(trip)}
    rows=[]
    def add(coef):   # sum coef*y <= 0
        v=np.zeros(len(trip))
        for t,c in coef: v[idx[t]]+=c
        if np.abs(v).sum()>0: rows.append(v)
    if use_J:
        R=[r for r in itertools.product(range(4),repeat=n) if sum(r)==3]
        Rset={r:runs_to_triple(r) for r in R}
        for r in R:                      # target run vector r (only one per triple needed, but cheap)
            for r1 in R:
                r2=tuple(2*a-b for a,b in zip(r,r1))
                if min(r2)>=0 and r2 in Rset and r1<=r2: add([(Rset[r],2),(Rset[r1],-1),(Rset[r2],-1)])
    if use_RP:
        for t in trip:
            w=word(t); L=len(w)
            sites=[(k,'L') for k in range(L)]+[(k,'G') for k in range(L)]  # letter k, or gap after letter k
            for s1,s2 in itertools.combinations(sites,2):
                def split(s):  # returns (X, start-of-right-part index, end-of-left index) in a doubled string
                    k,typ=s
                    return (w[k],k,k+1) if typ=='L' else ('',k+1,k+1)
                X,a0,a1=split(s1); Y,b0,b1=split(s2)
                if a1>b0: continue
                Lp=w[a1:b0]; Rp=(w+w)[b1:L+a0]
                w1=X+Lp+Y+Lp[::-1]; w2=X+Rp[::-1]+Y+Rp
                if w1.count('A')!=3 or w2.count('A')!=3: continue
                t1,t2=triple_of_word(w1),triple_of_word(w2)
                if t1 is None or t2 is None or sum(t1)!=n or sum(t2)!=n: continue
                add([(t,2),(t1,-1),(t2,-1)])
    if use_E:
        for c in range(0,n+1):
            for q in range(c,n+1):
                if 2*c+q==n and (c+q)%2==0: h=(c+q)//2; add([(canon((c,h,h)),1),(canon((c,c,q)),-1)])
            for p in range(0,c+1):
                if 2*c+p==n and (c+p)%2==0: h=(c+p)//2; add([(canon((c,h,h)),1),(canon((c,p,c)),-1)])
    return trip,idx,np.array(rows)
def certify(n,**kw):
    trip,idx,Aub=build(n,**kw); bal=canon((n//3+(1 if i<n%3 else 0)) for i in range(3)); fails=[]
    for t in trip:
        if t==bal: continue
        cobj=np.zeros(len(trip)); cobj[idx[t]]=1; cobj[idx[bal]]=-1
        r=linprog(cobj,A_ub=Aub,b_ub=np.zeros(len(Aub)),bounds=[(None,None)]*len(trip),method='highs')
        if r.status==3 or (r.status==0 and r.fun< -1e-9): fails.append(t)
    return len(trip)-1,fails
if __name__=='__main__':
    for n in range(3,int(sys.argv[1]) if len(sys.argv)>1 else 13):
        out=[]
        for name,kw in [('J+RP',dict(use_E=False)),('J+RP+E',{})]:
            tot,f=certify(n,**kw); out.append(f"{name}: {tot-len(f)}/{tot}" + (f" miss {f}" if f and len(f)<=6 else (f" miss {len(f)}" if f else "")))
        print("n=",n," | ".join(out),flush=True)
