"""Class a, B-basis: M = U^T A U.  Sign of triangle products T_jkl = M_jk M_kl M_lj (distinct j,k,l).
d=3: one triangle.  Also general PD for comparison."""
import numpy as np
rng=np.random.default_rng(1)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
for d in (3,4,5):
  for cls in ('class a','general'):
    neg=tot=0; negtri=0; tottri=0
    while tot<5000:
        sc=rng.uniform(.5,4); A=randpd(d,sc); B=randpd(d,sc)
        w,U0=np.linalg.eigh(A); A=np.diag(w); B=U0.T@B@U0; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        isa=(B>=0).all()
        if (cls=='class a')!=isa: continue
        tot+=1; bw,U=np.linalg.eigh(B); M=U.T@A@U; anyneg=False
        for j in range(d):
            for k in range(j+1,d):
                for l in range(k+1,d):
                    T=M[j,k]*M[k,l]*M[l,j]; tottri+=1
                    if T< -1e-12*np.abs(M).max()**3: negtri+=1; anyneg=True
        neg+=anyneg
    print(f"d={d} {cls}: pairs with a negative triangle {neg}/{tot}; negative triangles {negtri}/{tottri}")
