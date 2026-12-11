"""Map of the unit step  F(c,p,q) >= F(c,p+1,q-1)  (p+1 <= q-1) in class a, by the sign of (p+1)-c.
Batched matrix-log generator (as sub_mid.py); float screen then 60-digit confirmation."""
import numpy as np, mpmath as mp, sys, collections
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); K=int(sys.argv[2]); d=int(sys.argv[3]); S=int(sys.argv[4])
def batch_pd(K,sc):
    X=rng.normal(size=(K,d,d))*sc[:,None,None]; X=(X+np.swapaxes(X,1,2))/2
    w,V=np.linalg.eigh(X); return V@(np.exp(w)[...,None]*np.swapaxes(V,1,2))
sc=rng.uniform(1,4,K); A=batch_pd(K,sc); B=batch_pd(K,sc)
w,U=np.linalg.eigh(A); Ad=np.zeros_like(A); Ad[:,range(d),range(d)]=w
B=np.swapaxes(U,1,2)@B@U; sg=np.sign(B[:,0,:]); sg[sg==0]=1; B=B*sg[:,:,None]*sg[:,None,:]
keep=(B>=0).all(axis=(1,2)); Ad=Ad[keep]; B=B[keep]
P=[np.broadcast_to(np.eye(d),B.shape).copy()]
for _ in range(2*S+2): P.append(P[-1]@B)
Fv=lambda l: np.trace(Ad@P[l[0]]@Ad@P[l[1]]@Ad@P[l[2]],axis1=1,axis2=2)
tests=collections.Counter(); cands=collections.defaultdict(list)
for c in range(1,S+1):
    for s in range(2,2*S+1):
        for p in range(0,s):
            q=s-p
            if p+1>q-1: continue
            f0=Fv((c,p,q)); f1=Fv((c,p+1,q-1)); k=(p+1)-c
            tests[k]+=len(f0)
            for i in np.where(f0<f1*(1-1e-9))[0]: cands[k].append((i,c,p,q))
conf=collections.Counter(); ex={}
for k,lst in cands.items():
    for (i,c,p,q) in lst[:200]:
        Am=mp.matrix(Ad[i].tolist()); Bm=mp.matrix(B[i].tolist())
        def F(l):
            R=mp.eye(d)
            for t in l:
                R=R*Am
                for _ in range(t): R=R*Bm
            return sum(R[j,j] for j in range(d))
        if F((c,p,q))<F((c,p+1,q-1)): conf[k]+=1; ex.setdefault(k,(c,p,q))
print("pairs",len(Ad))
for k in sorted(tests): print(f"(p+1)-c={k:+d}: tests {tests[k]}, float cands {len(cands[k])}, confirmed(of<=200) {conf[k]}, e.g. {ex.get(k)}")
