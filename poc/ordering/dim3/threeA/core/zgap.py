# Find near-zero configurations of D=F(2,1,3)-F(2,2,2), normalized so commuting pairs don't count.
import numpy as np, scipy.optimize as so, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
d=3
def unpack(v):
    a=v[:d]**2; N=v[d:].reshape(d,d)**2; B=N@N.T; return a,B
def mp(B,k): return np.linalg.matrix_power(B,k)
def F(a,B,l):
    A=np.diag(a); return np.trace(A@mp(B,l[0])@A@mp(B,l[1])@A@mp(B,l[2]))
def obj(v):
    a,B=unpack(v)
    s=np.trace(B); a=a/a.sum(); B=B/s
    D=F(a,B,(2,1,3))-F(a,B,(2,2,2))
    C=np.diag(a)@B-B@np.diag(a); nc=np.sum(C**2)
    return D/(nc*np.trace(mp(B,4))*np.sum(a**3)+1e-300)
best=[]
for t in range(300):
    v=rng.normal(size=d+d*d)
    r=so.minimize(obj,v,method='L-BFGS-B',options={'maxiter':3000})
    best.append((r.fun,r.x))
best.sort(key=lambda t:t[0])
for f,x in best[:5]:
    a,B=unpack(x); a=a/a.sum(); B=B/np.trace(B)
    print("ratio",f); print(" a",np.round(a,5)); print(" B\n",np.round(B,5)); print(" eigB",np.round(np.linalg.eigvalsh(B),5))
