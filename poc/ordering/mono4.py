import numpy as np
from mpmath import mp, mpf, matrix, exp as mexp, sqrt as msqrt
exec(open('abel.py').read().split("rng=")[0])
def Zf(k,a,c,tau):
    B=np.array([[1,tau],[tau,1]])/np.sqrt(1-tau**2); M=np.eye(2)
    for ki in k: M=M@np.diag([np.exp(a*(ki+c)),np.exp(-a*(ki+c))])@B
    return np.trace(M)
mp.dps=50
def Zm(k,a,c,tau):
    a,c,tau=mpf(a),mpf(c),mpf(tau); B=matrix([[1,tau],[tau,1]])/msqrt(1-tau**2); M=matrix([[1,0],[0,1]])
    for ki in k: M=M*matrix([[mexp(a*(ki+c)),0],[0,mexp(-a*(ki+c))]])*B
    return M[0,0]+M[1,1]
taus=np.linspace(0.01,0.999,80); sus=[]
for n in range(3,8):
    for m in range(1,10):
        if n+m>13: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.05,0.5,2.0):
                for c in (0.0,0.4,-0.7,2.0):
                    v=np.array([Zf(k,a,c,t)-Zf(C,a,c,t) for t in taus])
                    if np.any(np.diff(v)< -1e-9*np.abs(v).max()): sus.append((k,C,a,c))
print("suspects (float64):",len(sus))
real=0
for k,C,a,c in sus:
    v=[Zm(k,a,c,t)-Zm(C,a,c,t) for t in taus]
    drops=[i for i in range(len(v)-1) if v[i+1]<v[i]]
    if drops: real+=1; print("REAL drop:",k,a,c,"at tau",taus[drops[0]],"min D",float(min(v)))
print("real non-monotone after 50-digit recheck:",real)
