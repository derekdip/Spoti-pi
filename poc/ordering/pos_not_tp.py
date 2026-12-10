import numpy as np
from scipy.optimize import minimize
exec(open('gen_nxn.py').read().split("for d in")[0])
rng=np.random.default_rng(15); d=3
def f_make(w,c):
    def f(x):
        A=np.diag(np.exp(np.clip(x[:d],-3,3))); B=np.exp(np.clip(x[d:],-3,3)).reshape(d,d)  # entrywise positive, arbitrary minors
        tc=tr(c,A,B); return (tr(w,A,B)-tc)/abs(tc)
    return f
worst=(1e9,None,None)
for (m,n) in [(3,3),(4,3),(4,4),(5,3)]:
    c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
    for w in necklaces(m,n):
        if w==c: continue
        for s in range(8):
            r=minimize(f_make(w,c),rng.normal(size=d+d*d),method='Nelder-Mead',options={'maxiter':3000})
            if r.fun<worst[0]: worst=(r.fun,(m,n,w),r.x)
x=worst[2]; B=np.exp(np.clip(x[d:],-3,3)).reshape(d,d)
m2=[np.linalg.det(B[np.ix_(I,J)]) for I in [(0,1),(0,2),(1,2)] for J in [(0,1),(0,2),(1,2)]]
print("positive (not TP) B, d=3: most negative relative gap",worst[0],worst[1],"| min 2x2 minor of B:",min(m2))
# d=4 and random sampling with strongly non-TP B (negative 2x2 minors)
for d in (3,4):
    tot=fail=neg=0
    for t in range(400):
        A=np.diag(np.exp(rng.uniform(-2,2,size=d))); B=np.exp(rng.uniform(-3,3,size=(d,d)))
        mins=min(np.linalg.det(B[np.ix_(I,J)]) for I in itertools.combinations(range(d),2) for J in itertools.combinations(range(d),2)); neg+=mins<0
        for (m,n) in [(4,3),(5,3),(4,4),(6,4)]:
            ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n)); T={w:tr(w,A,B) for w in ws}
            tot+=1; fail+= min(T.values())<T[c]*(1-1e-10)
    print(f"d={d} random positive B ({neg}/400 not TP2): Christoffel not min in {fail}/{tot}")
