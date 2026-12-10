"""Sub-lemma: c>=1 integer, u,v>=0:  F(c,u+1,v+1)^2 <= F(c,u+2,v) F(c,u,v+2),
F(l1,l2,l3)=tr(A B^l1 A B^l2 A B^l3), A positive diagonal.  Which hypotheses on B are needed?
 (i) B entrywise >0 and PD (class a)   (ii) B PD, signs arbitrary   (iii) B entrywise >0, indefinite
Also convex (not log) version, and the reduction check: three-A Christoffel minimality via the algorithm."""
import numpy as np
rng=np.random.default_rng(4)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
def sample(kind):
    while True:
        d=rng.integers(3,6); sc=rng.uniform(1,4); A=randpd(d,sc)
        w,U=np.linalg.eigh(A); A=np.diag(w)
        if kind=='indef':
            G=np.exp(rng.normal(0,sc,(d,d))); B=(G+G.T)/2
            if np.linalg.eigvalsh(B).min()>0: continue
            return A,B
        B=U.T@randpd(d,sc)@U
        if kind=='a':
            s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
            if (B<0).any(): continue
        else:
            s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
            if not (B<0).any(): continue
        return A,B
for kind in ('a','pd-signed','indef'):
    lv=cv=tot=0
    for t in range(2000):
        A,B=sample(kind)
        for c in (1,2,3):
            for u in range(4):
                for v in range(4):
                    m,p,q=F((c,u+1,v+1),A,B),F((c,u+2,v),A,B),F((c,u,v+2),A,B); tot+=1
                    if p+q<2*m*(1-1e-9): cv+=1
                    if p>0 and q>0 and m*m>p*q*(1+1e-9): lv+=1
                    elif (p<=0 or q<=0): lv+=1
    print(f"{kind}: convexity violations {cv}/{tot}, log-convexity violations {lv}/{tot}",flush=True)
