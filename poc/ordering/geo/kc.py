# check tr(K * C) = (mu-3) tr C for Christoffel C (insert commutator K=A^-1B^-1AB at the start), many (m,n), random pairs
import numpy as np, math
rng=np.random.default_rng(2)
def christ(m,n):
    N=m+n; s=[((t+1)*m)//N-(t*m)//N for t in range(N)]; return ['a' if c else 'b' for c in s]
bad=0; tot=0; ratios=[]
for trial in range(200):
    lam=1+3*rng.random(); r=0.05+2*rng.random(); p=0.5+2*rng.random(); q=(1+r*r)/p
    A=np.diag([lam,1/lam]); B=np.array([[p,r],[r,q]]); M={'a':A,'b':B}
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    K=np.linalg.inv(A)@np.linalg.inv(B)@A@B
    for m in range(1,7):
        for n in range(1,7):
            if math.gcd(m,n)!=1: continue
            C=np.eye(2)
            for c in christ(m,n): C=C@M[c]
            best=min(abs(np.trace(np.linalg.matrix_power(np.eye(2),1)@C)),1e300)
            # try inserting K at every cyclic position of C
            w=christ(m,n); vals=[]
            for i in range(len(w)):
                P=np.eye(2)
                for c in w[:i]: P=P@M[c]
                P=P@K
                for c in w[i:]: P=P@M[c]
                vals.append(np.trace(P)/np.trace(C))
            tot+=1; ratios.append((mu,min(vals),max(vals)))
print("min over positions of tr(K-inserted C)/tr C vs (mu-3):")
for mu,lo,hi in sorted(ratios)[::150]: print(f"  mu={mu:7.3f}  min ratio={lo:8.4f}  max ratio={hi:8.4f}  mu-3={mu-3:8.4f}")
