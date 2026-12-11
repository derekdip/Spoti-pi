# What does balance force?  Compare candidate simpler conditions at the balanced gauge (d=3):
#  (a) lam_max(sym(PN)) <= tr(PN)                         [the lemma]
#  (b) diag(PN) entries: max_i (PN)_ii <= sum_{j!=i}(PN)_jj ? (diagonal "triangle" condition)
#  (c) lam_max(sym(PN)) <= tr(PN) also at the "equal diagonal" gauge P_ii = N_ii
#  (d) lam_max(sym(PN)) <= tr(PN) at gauge balancing PN itself (row sums = column sums of PN)
import numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
rng=np.random.default_rng(17); d=3
def balance(W):
    L=np.log(W)
    def fg(x):
        E=L+x[None,:]-x[:,None]; m=E.max(); w=np.exp(E-m); f=w.sum(); return m+np.log(f),(w.sum(0)-w.sum(1))/f
    r=minimize(fg,np.zeros(d),jac=True,method='BFGS',options={'gtol':1e-14,'maxiter':10000}); return r.x
def apply(P,N,x):
    Dl=np.diag(np.exp(x/2)); Di=np.diag(np.exp(-x/2)); return Dl@P@Dl, Di@N@Di
def lam(P,N):
    l=np.linalg.eigvalsh((P@N+N@P)/2); return l[0]+l[1]>=-1e-10
cnt=np.zeros(5); n=0
for t in range(5000):
    X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3)
    P=X@X.T; N=Y@Y.T
    xb=balance((N@P@N@P)*(P@N).T); Pb,Nb=apply(P,N,xb)
    dg=np.diag(Pb@Nb); b=np.max(dg)<=dg.sum()-np.max(dg)+1e-12
    xe=0.5*np.log(np.diag(N)/np.diag(P)); Pe,Ne=apply(P,N,xe)
    xp=balance(P@N); Pp,Np=apply(P,N,xp)   # makes PN have equal row/col sums (gauge acts on PN by similarity)
    cnt+=[lam(Pb,Nb), b, lam(Pe,Ne), lam(Pp,Np), lam(P,N)]; n+=1
print("fractions: [lemma@balanced, diag-triangle@balanced, lemma@equal-diag gauge, lemma@PN-balanced gauge, lemma@original]")
print(np.round(cnt/n,4))
