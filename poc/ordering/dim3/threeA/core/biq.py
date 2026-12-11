import sympy as sp
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Zps=Z*ps; Ztom=Z.T*om
Phi=sum(W[i,j]*Zps[i]*Ztom[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=sp.expand(((Z*Z.T)**3).trace())
P=sp.expand(sp.simplify((Phi-T3)*X*Yv))
Pp=sp.Poly(P,X,Yv)
for m,c in sorted(Pp.terms()): print(m, sp.factor(c))
