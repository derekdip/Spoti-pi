import numpy as np, itertools
from scipy.optimize import minimize
exec(open('gen_nxn.py').read().split("for d in")[0])
rng=np.random.default_rng(13)
def tp_kernel(xs,ell,h):  # symmetric totally positive: Gaussian kernel; field A=diag(exp(h*x)) monotone
    X=np.array(xs); B=np.exp(-(X[:,None]-X[None,:])**2/ell**2); A=np.diag(np.exp(h*X)); return A,B
def check(A,B,words):
    out=[]
    for (m,n) in words:
        ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
        T={w:tr(w,A,B) for w in ws}; out.append((min(T.values())<T[c]*(1-1e-10), max(T.values())>T['a'*m+'b'*n]*(1+1e-10)))
    return out
W=[(3,2),(4,3),(5,3),(4,4),(5,4),(6,4),(7,3)]
for d in (3,4,5):
    mf=Mf=tot=0
    for t in range(300):
        xs=np.sort(rng.uniform(-1,1,size=d)); A,B=tp_kernel(xs,rng.uniform(.2,2),rng.uniform(.2,3))
        for a_,b_ in check(A,B,W): tot+=1; mf+=a_; Mf+=b_
    print(f"TP chain d={d}: cases {tot}; Christoffel not min {mf}; clustered not max {Mf}")
# also: does 'clustered is max' survive for general SPD d x d? adversarial
from scipy.linalg import expm
d=3; k=6; iu=np.triu_indices(d)
def unpack(x):
    out=[]
    for part in (x[:k],x[k:]):
        S=np.zeros((d,d)); S[iu]=np.clip(part,-2.5,2.5); S=S+S.T-np.diag(np.diag(S)); out.append(expm(S))
    return out
worst=0
for (m,n) in [(3,3),(4,3),(4,4)]:
    for w in necklaces(m,n):
        cl='a'*m+'b'*n
        f=lambda x:(lambda A,B:-(tr(w,A,B)-tr(cl,A,B))/tr(cl,A,B))(*unpack(x))
        for s in range(5):
            r=minimize(f,rng.normal(size=2*k),method='Nelder-Mead',options={'maxiter':4000}); worst=min(worst,r.fun)
print("SPD 3x3: max over words of (tr W - tr clustered)/tr clustered =", -worst)
