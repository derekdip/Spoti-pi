import sympy as sp
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace(); P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
Pt=sp.factor(P.subs(r,0)); print("r=0:",Pt)
print(sp.collect(sp.expand(Pt/ (p*q*s) if sp.simplify(Pt/(p*q*s)).is_polynomial(p,q,s,X,Yv) else Pt),[X,Yv]))
