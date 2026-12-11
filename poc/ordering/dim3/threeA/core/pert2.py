import sympy as sp
a,b,e,X,Yv=sp.symbols('a b epsilon X Y',positive=True)
Z=sp.Matrix([[1,a],[b,a*b+e]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace(); P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
P11=sp.factor(P.subs({X:b,Yv:a})); print("P at (b,a):",P11)
import pickle; pickle.dump(P,open('P.pkl','wb'))
