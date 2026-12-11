import sympy as sp, time
p,q,r,s,X,Yv=sp.symbols('p q r s X Y',positive=True)
Z=sp.Matrix([[p,q],[r,s]]); Y=Z*Z.T*Z; W=Z.multiply_elementwise(Y)
om=sp.Matrix([1,X]); ps=sp.Matrix([1,Yv])
Phi=sum(W[i,j]*(Z*ps)[i]*(Z.T*om)[j]/(om[i]*ps[j]) for i in range(2) for j in range(2))
T3=((Z*Z.T)**3).trace(); P=sp.expand(sp.cancel((Phi-T3)*X*Yv))
A=P.coeff(X,2);B=P.coeff(X,1);C=P.coeff(X,0)
t=time.time(); Dq=sp.expand(4*A*C-B**2); f=sp.factor_list(Dq)
print("factor time %.1fs"%(time.time()-t))
for fac,mult in f[1]: print("mult",mult,"deg in Y",sp.degree(fac,Yv),"nterms",len(sp.Add.make_args(sp.expand(fac))))
print("const",f[0])
# check B: factor
print("B factors:",[(sp.degree(g,Yv),m) for g,m in sp.factor_list(B)[1]])
