import itertools, numpy as np
exec(open('abel.py').read().split("rng=")[0])
def Z_direct(k,a,c,tau):
    B=np.array([[1,tau],[tau,1]]); M=np.eye(2)
    for ki in k: M=M@np.diag([np.exp(a*(ki+c)),np.exp(-a*(ki+c))])@B
    return np.trace(M)
def Psi(k,a,c,u):
    n=len(k); t=np.tanh(a*(np.array(k)+c)); tot=0.0
    for sig in itertools.product([0,1],repeat=n):
        w=u**sum(sig)
        for i in range(n):
            if sig[i-1]!=sig[i]: w*=t[i]
        tot+=w
    return tot
# sanity: Z_direct proportional to prod cosh * Psi
k=(0,2,1,0,1); a,c,tau=0.6,0.3,0.4; u=(1-tau)/(1+tau)
r1=Z_direct(k,a,c,tau)/(np.prod(np.cosh(a*(np.array(k)+c)))*Psi(k,a,c,u)); r2=Z_direct((1,1,0,1,1),a,c,tau)/(np.prod(np.cosh(a*(np.array((1,1,0,1,1))+c)))*Psi((1,1,0,1,1),a,c,u))
print("factorization constant check:",r1,r2)
tot=bad=0; ex=[]
for n in range(3,9):
    for m in range(1,11):
        if n+m>14: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.05,0.5,2.0):
                for c in (0.0,0.4,-0.7,2.0):
                    for u in (0.05,0.4,0.9):
                        tot+=1
                        if Psi(k,a,c,u)<Psi(C,a,c,u)*(1-1e-10): bad+=1; len(ex)<5 and ex.append((k,a,c,u))
print("Psi minimal at balanced? checks",tot,"failures",bad); print(ex)
