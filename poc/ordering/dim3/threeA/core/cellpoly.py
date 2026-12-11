import sympy as sp, time
a11,a12,a21,a22,b11,b12,b21,b22,s1,s2,t1,t2=V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22 s1 s2 t1 t2',nonnegative=True)
# coords: c11,c12,c21,c22,sig1,sig2,tau1,tau2
p1=sp.Matrix([a11,a12,0,0,s1,0,0,0]); p2=sp.Matrix([0,0,a21,a22,0,s2,0,0])
n1=sp.Matrix([b11,0,b21,0,0,0,t1,0]); n2=sp.Matrix([0,b12,0,b22,0,0,0,t2])
# Gram form: G_pp diag, X = <p_i,n_j>, G_nn diag
Gp=sp.diag(p1.dot(p1),p2.dot(p2)); Gn=sp.diag(n1.dot(n1),n2.dot(n2))
X=sp.Matrix([[p1.dot(n1),p1.dot(n2)],[p2.dot(n1),p2.dot(n2)]])
XX=X*X.T
t=time.time()
D=sp.expand((XX*Gp*X*Gn*X.T).trace()-(XX*XX*XX).trace())
P=sp.Poly(D,*V); terms=P.terms()
neg=[(m,c) for m,c in terms if c<0]
print("terms",len(terms),"negative",len(neg),"time",time.time()-t)
for m,c in neg[:30]: print(c, sp.Mul(*[v**e for v,e in zip(V,m)]))
