import sympy as sp
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
b1,b2,a1,a2=sp.symbols('b1 b2 a1 a2',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace(); P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
sub={p:b1*a1,q:b1*a2,r:b2*a1,s:b2*a2,X:b2/b1,Yv:a2/a1}
print("P on zero set:",sp.simplify(P.subs(sub)))
sub2={p:b1*a1,q:b1*a2,r:b2*a1,s:b2*a2,X:b1/b2,Yv:a1/a2}
print("alt (inverted ratios):",sp.simplify(P.subs(sub2)))
