import sympy as sp
l,p,r=sp.symbols('lambda p r',positive=True)
u1,u2,v1,v2=sp.symbols('u1 u2 v1 v2')
q=(1+r**2)/p
A=sp.diag(l,1/l); B=sp.Matrix([[p,r],[r,q]])
AB=A*B; BA=B*A
u=sp.Matrix([u1,u2]); v=sp.Matrix([v1,v2])
Phi=lambda w: l**2*p**2*w[0]**2+(l**2+1)*p*r*w[0]*w[1]+(1+r**2)*w[1]**2
d1=sp.Matrix.hstack(BA*u,AB*u).det()
d2=sp.Matrix.hstack(AB.T*v,BA.T*v).det()
c=-r*(l**2-1)/(l**2*p)
print(sp.simplify(d1-c*Phi(u)), sp.simplify(d2-c*Phi(v)))
Q=sp.Matrix(2,2,sp.symbols('a b c d'))
P=u*v.T
t=lambda X,Y:(P*X*Q*Y).trace()
lhs=t(AB,BA)*t(BA,AB)-t(BA,BA)*t(AB,AB)
print(sp.simplify(sp.expand(lhs-Q.det()*d1*d2)))
mu=sp.trace(A)**2+sp.trace(B)**2+sp.trace(AB)**2-sp.trace(A)*sp.trace(B)*sp.trace(AB)
print(sp.simplify(c**2-(4-mu)/(l*p)**2))
