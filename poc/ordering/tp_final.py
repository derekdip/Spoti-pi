import numpy as np, itertools
from scipy.optimize import minimize
exec(open('tp_refine.py').read().split("def gen_tp2_not_tp3")[0])
# 1) margins of failures in the bad class
worst=0
for t in range(700):
    d=3; B=tp_from(rng.normal(size=(d-1)**2*2+d),d,False); A=np.diag(np.exp(rng.uniform(-2,2,d)))
    for (m,n) in [(4,3),(5,3),(4,4),(6,4),(5,5)]:
        ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n)); T={w:tr(w,A,B) for w in ws}
        worst=min(worst,(min(T.values())-T[c])/T[c])
print("bad class (non-symmetric B, unordered fields): largest relative loss of Christoffel =",worst)
# 2) symmetric, entrywise positive but not TP, A diagonal
tot=fail=0
for t in range(700):
    d=3; X=np.exp(rng.uniform(-2,2,size=(d,d))); B=(X+X.T)/2; A=np.diag(np.exp(rng.uniform(-2,2,d)))
    if minors_ok(B,2) and np.linalg.det(B)>0: continue
    for (m,n) in [(4,3),(5,3),(4,4),(6,4)]:
        ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n)); T={w:tr(w,A,B) for w in ws}
        tot+=1; fail+= min(T.values())<T[c]*(1-1e-10)
print(f"symmetric positive non-TP B, A diagonal: Christoffel not min {fail}/{tot}")
# 3) adversarial on good classes
def adv(d,sym,srt,label):
    npB=(d-1)**2*(1 if sym else 2)+d; worst=(0,None)
    for (m,n) in [(4,3),(4,4),(5,3)]:
        c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
        for w in necklaces(m,n):
            if w==c: continue
            def f(x):
                h=np.clip(x[:d],-3,3); h=np.sort(h) if srt else h
                A=np.diag(np.exp(h)); B=tp_from(x[d:],d,sym); tc=tr(c,A,B); return (tr(w,A,B)-tc)/abs(tc)
            for s in range(3):
                for method in ('Nelder-Mead','Powell'):
                    r=minimize(f,rng.normal(size=d+npB)*1.5,method=method,options={'maxiter':3000})
                    if r.fun<worst[0]: worst=(r.fun,(m,n,w))
    print(f"adversarial {label}: most negative relative gap {worst[0]:.3g} {worst[1]}",flush=True)
adv(3,True,False,"d=3 symmetric TP B, unordered fields")
adv(3,False,True,"d=3 non-symmetric TP B, ordered fields")
adv(3,False,False,"d=3 non-symmetric TP B, unordered fields (should fail)")
