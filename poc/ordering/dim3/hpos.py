"""Class a. In B's eigenbasis (B=diag(beta)), M = A.  H_c = (M D^c M) o M (Hadamard).
Transfer function h(p)=sum_jk H_jk beta_j^p beta_k^{s-p} = tr(A B^c A B^p A B^{s-p}).
Q1: is H_c entrywise >= 0 for c>=1?  Q2: discrete log-convexity F(c,u+1,v+1)^2 <= F(c,u+2,v)F(c,u,v+2)."""
import numpy as np
rng=np.random.default_rng(3)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
neg={c:0 for c in (0,1,2,3,5)}; lc={c:0 for c in (0,1,2,3)}; lct=0; pairs=0
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
while pairs<3000:
    d=rng.integers(3,6); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
    w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
    if (B<0).any(): continue
    pairs+=1; bw,V=np.linalg.eigh(B); M=V.T@A@V
    for c in neg:
        H=(M@np.diag(bw**c)@M)*M
        if (H< -1e-12*np.abs(H).max()).any(): neg[c]+=1
    for c in lc:
        for u in range(0,4):
            for v in range(0,4):
                lct+=(c==0)
                if F((c,u+1,v+1),A,B)**2>F((c,u+2,v),A,B)*F((c,u,v+2),A,B)*(1+1e-9): lc[c]+=1
print("pairs",pairs,"; H_c has a negative entry (count of pairs):",neg)
print("discrete log-convexity violations by c (of",lct,"each):",lc)
