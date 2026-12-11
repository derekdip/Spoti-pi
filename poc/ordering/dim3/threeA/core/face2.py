import numpy as np, itertools
rng=np.random.default_rng(21)
def g(D,X1,X2,X3): return np.trace(D@X2@D@X1@D@X3)-np.trace(np.linalg.matrix_power(D@X2,3))
# (a) sign alignment of off-diagonals of B,B^2,B^3 compressions when beta>=0
mis=0;n=0;qneg=0
for t in range(100000):
    X=rng.normal(size=(3,3))*rng.uniform(0.1,1,(3,3));B=X@X.T
    if B[0,1]*B[1,2]*B[2,0]<0: continue
    n+=1; B2=B@B;B3=B2@B
    s=[np.sign(M[1,2]) for M in (B,B2,B3)]
    if len(set(s))>1: mis+=1
print("(a) beta>=0: off-diag signs of B,B^2,B^3 on face {1,2} misaligned in",mis,"of",n)
# (b) general 2x2 lemma: X1,X2,X3 nonneg 2x2, [[X1,X2],[X2,X3]] PSD, D pos diag
bad=0;n=0
for t in range(200000):
    Z=rng.normal(size=(4,4))*rng.uniform(0.05,1,(4,4)); M=Z@Z.T
    X1,X2,X3=M[:2,:2],M[:2,2:],M[2:,2:]
    if not np.allclose(X2,X2.T): X2=(X2+X2.T)/2; M[:2,2:]=X2;M[2:,:2]=X2
    if np.linalg.eigvalsh(M).min()<0: continue
    if min(X1[0,1],X2[0,1],X3[0,1])<0: continue
    n+=1; D=np.diag(np.exp(rng.normal(size=2)*2))
    if g(D,X1,X2,X3)< -1e-12*np.abs(D).max()**3*np.trace(M)**3: bad+=1
print("(b) general 2x2 lemma (block PSD, nonneg off-diag): violations",bad,"of",n)
