import sympy as sp, numpy as np
from scipy.optimize import minimize
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',positive=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T; T3=sp.expand((ZZ**3).trace())
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace())-T3
f=sp.lambdify([V],D/T3,'numpy')
rng=np.random.default_rng(3); pts=[]
for s in range(300):
    x0=1+0.3*rng.normal(size=8)
    r=minimize(lambda l:f(np.exp(l)),np.log(np.abs(x0)),method='BFGS',options={'gtol':1e-12})
    if r.fun<1e-10: pts.append(np.exp(r.x))
print("found",len(pts),"zeros (D/T3<1e-10) from 300 starts near 1")
for p in pts[:6]:
    a=p[:4].reshape(2,2);b=p[4:].reshape(2,2);z=a*b
    g=(a**2).sum(1);h=(b**2).sum(0)
    print("detZ/|Z|^2=%.1e g1/g2=%.4f h1/h2=%.4f"%(np.linalg.det(z)/np.sum(z*z),g[0]/g[1],h[0]/h[1]), " a/a11:",np.round(a/a[0,0],4).ravel()," b/b11:",np.round(b/b[0,0],4).ravel())
