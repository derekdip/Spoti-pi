"""4-cycle form of F(2,1,3)-F(2,2,2) (class a): D = sum_k <A b_k, N (alpha_k I - A) b_k>, N = B^2 A B^2, b_k = B e_k.
Verify identity; test per-k sign; test the general version F(c,c-1,c+1)-F(c,c,c) with N = B^c A B^c."""
import numpy as np
rng=np.random.default_rng(2)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def classa(d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return A/A.max(), B/np.linalg.eigvalsh(B).max()
mp=np.linalg.matrix_power
negk=0; tot=0; err=0
for _ in range(5000):
    A,B=classa(rng.integers(3,6),rng.uniform(.5,4)); a=np.diag(A)
    for c in (2,):
        N=mp(B,c)@A@mp(B,c); D=np.trace(A@mp(B,c)@A@mp(B,c-1)@A@mp(B,c+1))-np.trace(mp(A@mp(B,c),3))
        terms=[(A@B[:,k])@N@((a[k]-a)*B[:,k]) for k in range(len(a))]
        err=max(err,abs(sum(terms)-D)/max(abs(D),1e-300)*(abs(D)>1e-12))
        tot+=1; negk+= min(terms)< -1e-12*max(abs(np.array(terms)).max(),1e-300)
print("identity max rel err",err,"; pairs with some negative per-k term:",negk,"/",tot)
