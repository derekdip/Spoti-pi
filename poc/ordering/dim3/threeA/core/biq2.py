import sympy as sp, numpy as np
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace()
P=sp.Poly(sp.expand(sp.cancel((Phi-T3)*X*Yv)),X,Yv)
c={m:sp.lambdify((p,q,r,s),cc) for m,cc in P.terms()}
rng=np.random.default_rng(32); amgm=0; disc=0; n=0; truemin=[]
ys=np.exp(np.linspace(-12,12,2001))
for t in range(20000):
    z=np.abs(rng.normal(size=4))**rng.uniform(0.3,3)
    C={m:f(*z) for m,f in c.items()}
    N=-C[(1,1)]
    am=2*(np.sqrt(C[(0,0)]*C[(2,2)])+np.sqrt(C[(0,2)]*C[(2,0)])+np.sqrt(C[(0,1)]*C[(2,1)])+np.sqrt(C[(1,0)]*C[(1,2)]))
    amgm+=am<N*(1-1e-12)
    A=C[(2,0)]+C[(2,1)]*ys+C[(2,2)]*ys**2; B=C[(1,0)]+C[(1,1)]*ys+C[(1,2)]*ys**2; Cc=C[(0,0)]+C[(0,1)]*ys+C[(0,2)]*ys**2
    d=4*A*Cc-B**2; disc+=(d.min()< -1e-9*np.abs(B**2).max())
    ok=np.where(B<0, 4*A*Cc-B**2, 1.0); truemin.append((ok/np.maximum(B**2,1e-300)).min())
    n+=1
print("pairwise AM-GM sufficient fails:",amgm,"/",n)
print("4AC-B^2>=0 for all Y fails:",disc,"/",n)
print("true condition (4AC>=B^2 where B<0) min normalized:",min(truemin))
