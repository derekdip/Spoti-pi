# D(u) = (1-u^2)^(-n/2) * sum_j u^{2j} Delta_j ; test all Taylor coefficients S_J >= 0 (J=1..Jmax)
import itertools, numpy as np
from scipy.special import binom
exec(open('abel.py').read().split("rng=")[0])
def Deltas(k,C,n,a,c,cuts):
    out=[]
    for j in range(1,n//2+1):
        E=cuts[j]; out.append(2*np.cosh(a*(E@(np.array(k)+c))).sum()-2*np.cosh(a*(E@(np.array(C)+c))).sum())
    return np.array(out)
def scale(k,C,n,a,c,cuts):
    return sum(2*np.cosh(a*(cuts[j]@(np.array(C)+c))).sum() for j in cuts)
Jmax=60; tot=bad=0; ex=[]; firstbad={}
for n in range(3,10):
    cuts={j:np.array([signs_for_cuts(set(T),n) for T in itertools.combinations(range(n),2*j)]) for j in range(1,n//2+1)}
    for m in range(1,13):
        if n+m>16: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.02,0.2,0.7,1.5,3.0):
                for c in (0.0,0.37,-1.3,2.6,-0.5):
                    Dl=Deltas(k,C,n,a,c,cuts); sc=scale(k,C,n,a,c,cuts); tot+=1
                    S=[sum(binom(n/2+J-j-1,J-j)*Dl[j-1] for j in range(1,min(J,n//2)+1)) for J in range(1,Jmax+1)]
                    tol=1e-9*sc*max(1,binom(n/2+Jmax,Jmax))
                    neg=[J for J,s in zip(range(1,Jmax+1),S) if s< -1e-9*sc*binom(n/2+J,J)]
                    if neg:
                        bad+=1; firstbad[neg[0]]=firstbad.get(neg[0],0)+1
                        if len(ex)<6: ex.append((k,a,c,neg[:3]))
print("cases",tot,"with a negative Taylor coefficient:",bad,"| first negative J histogram:",firstbad); [print(e) for e in ex]
