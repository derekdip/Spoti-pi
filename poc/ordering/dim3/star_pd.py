"""Local inequality (star) for positive definite A,B in dimension d:
   tr(P BA Q BA) tr(P AB Q AB) < tr(P AB Q BA) tr(P BA Q AB),  P,Q words (possibly empty).
Also: are traces of words always positive?  Random PD pairs, d=2..6, random words."""
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
def randpd(d):
    S=rng.normal(size=(d,d))*rng.uniform(0.2,2.5); S=(S+S.T)/2; w,V=np.linalg.eigh(S); M=V@np.diag(np.exp(w))@V.T
    return M
def word(A,B,L,pa):
    M=np.eye(len(A)); w=''
    for _ in range(L):
        c=rng.random()<pa; M=M@(A if c else B); w+='A' if c else 'B'
    return M,w
viol=0; negtr=0; tot=0; worst=np.inf; exs=[]
for t in range(int(sys.argv[2])):
    d=int(rng.integers(2,7)); A=randpd(d); B=randpd(d); AB,BA=A@B,B@A
    P,pw=word(A,B,int(rng.integers(0,9)),rng.random()); Q,qw=word(A,B,int(rng.integers(0,9)),rng.random())
    T=lambda X,Y: np.trace(P@X@Q@Y)
    vals=[T(BA,BA),T(AB,AB),T(AB,BA),T(BA,AB)]
    tot+=1
    if min(vals)<=0: negtr+=1; exs.append(('neg',d,pw,qw)); continue
    lhs=vals[0]*vals[1]; rhs=vals[2]*vals[3]
    g=np.log(rhs/lhs); worst=min(worst,g)
    if g<-1e-9: viol+=1; exs.append(('viol',d,pw,qw,g))
print(f"tests={tot} nonpositive-trace={negtr} star-violations={viol} min log-gain={worst:.3e}")
for e in exs[:8]: print(e)
