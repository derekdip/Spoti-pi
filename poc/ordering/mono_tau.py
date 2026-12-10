# Is R(tau)=Z_k(tau)/Z_C(tau) nondecreasing on (0,1)?  d/dtau log Z = E[#X-insertions]/tau.
import itertools, numpy as np
exec(open('abel.py').read().split("rng=")[0])
def Zd(k,a,c,tau):
    B=np.array([[1,tau],[tau,1]]); M=np.eye(2)
    for ki in k: M=M@np.diag([np.exp(a*(ki+c)),np.exp(-a*(ki+c))])@B
    return np.trace(M)
taus=np.linspace(0.02,0.999,60)
tot=bad=0; ex=[]
for n in range(3,9):
    for m in range(1,12):
        if n+m>15: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.05,0.5,2.0):
                for c in (0.0,0.4,-0.7,2.0):
                    tot+=1
                    R=np.array([Zd(k,a,c,t)/Zd(C,a,c,t) for t in taus])
                    if np.any(np.diff(R)< -1e-12*R[:-1]): bad+=1; len(ex)<5 and ex.append((k,a,c,R.min(),R[0],R[-1]))
print("monotone ratio test: checks",tot,"non-monotone",bad); [print(e) for e in ex]
