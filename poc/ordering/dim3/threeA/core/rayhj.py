import numpy as np, itertools
from mpmath import mp, matrix, mpf
mp.dps=60
from scipy.linalg import expm, sqrtm
def sym(x,d=3):
    S=np.zeros((d,d)); S[np.triu_indices(d)]=x; return S+S.T-np.diag(np.diag(S))
x=np.load('/tmp/claude-0/-home-user-Spoti-pi/92024eda-3a0d-507b-aad3-895f717eb32f/scratchpad/wt/poc/ordering/dim3/threeA/core/hj_d3.npy')
P=expm(sym(x[:6]));Q=expm(sym(x[6:]));Qih=np.real(sqrtm(np.linalg.inv(Q)))
al,U=np.linalg.eigh(Qih@P@Qih);B=matrix((U.T@Q@U).tolist())
print("a =",al)
E=[matrix(3,3) for _ in range(3)]
for i in range(3): E[i][i,i]=1
B2=B*B;B3=B2*B
tr=lambda M:sum(M[i,i] for i in range(3))
c={}
for i,j,k in itertools.product(range(3),repeat=3):
    c[(i,j,k)]=tr(E[i]*B2*E[j]*B*E[k]*B3)-tr(E[i]*B2*E[j]*B2*E[k]*B2)
G=lambda a:sum(v*a[i]*a[j]*a[k] for (i,j,k),v in c.items())
print("G(a_hj) =",mp.nstr(G([mpf(t) for t in al]),8))
H=matrix(3,3)
for (i,j,k),v in c.items():
    for p in itertools.permutations((i,j,k)): H[p[0],p[1]]+=v
print("H eigs:",[mp.nstr(e,6) for e in mp.eigsy(H)[0]])
for f in range(3):
    o=[y for y in range(3) if y!=f]; m=None
    for lt in np.linspace(-12,12,2401):
        a=[mpf(0)]*3;a[o[0]]=mpf(1);a[o[1]]=mpf(10)**lt;g=G(a)/(1+a[o[1]])**3
        if m is None or g<m: m=g;best=lt
    print("face a%d=0: min G/(norm^3) = %s at log10 ratio %.2f"%(f,mp.nstr(m,6),best))
for lt in (6.5,7.0,7.29,7.5,8.0):
    a=[mpf(0),mpf(1),mpf(10)**lt]; A=matrix(3,3)
    for i in range(3): A[i,i]=a[i]
    F213=tr(A*B2*A*B*A*B3); F222=tr(A*B2*A*B2*A*B2)
    print("face a0=0, log10(a2/a1)=%.2f: F213/F222-1 = %s"%(lt,mp.nstr(F213/F222-1,8)))
print("B eigenvalues:",[mp.nstr(e,6) for e in mp.eigsy(B)[0]])
