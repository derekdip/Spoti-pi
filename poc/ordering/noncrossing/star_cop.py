import sympy as sp
l,k,t=sp.symbols('lambda kappa t',positive=True)
dP,dQ=sp.symbols('dP dQ',nonnegative=True)
A=sp.Matrix([[l,0],[1,1/l]]); B=sp.Matrix([[1/k,t],[0,k]])
x,y,z=A.trace(),B.trace(),(A*B).trace()
mu4=sp.factor(sp.simplify(x**2+y**2+z**2-x*y*z-4)); print("mu-4 =",mu4)
p11,p12,p21,p22,q11,q12,q21,q22=sp.symbols('p11 p12 p21 p22 q11 q12 q21 q22',nonnegative=True)
P=sp.Matrix([[p11,p12],[p21,p22]]); Q=sp.Matrix([[q11,q12],[q21,q22]])
AB,BA=A*B,B*A
T=lambda X,Y:(P*X*Q*Y).trace()
diff=sp.together(T(BA,BA)*T(AB,AB)-T(AB,BA)*T(BA,AB))   # LHS-RHS, expect (mu-4)*positive
num,den=sp.fraction(diff); print("den:",sp.factor(den))
num=sp.factor(num); 
# try to divide by mu-4 numerator
m4n,m4d=sp.fraction(sp.together(mu4)); print("mu-4 numerator:",m4n)
quo,rem=sp.div(sp.expand(num),sp.expand(m4n),t)
print("remainder zero:",sp.simplify(rem)==0)
for sub,name in [({p11:(dP+p12*p21)/p22, q11:(dQ+q12*q21)/q22},'elim p11,q11'),({p22:(dP+p12*p21)/p11, q22:(dQ+q12*q21)/q11},'elim p22,q22')]:
    e=sp.expand(sp.together(quo.subs(sub)))
    n2,d2=sp.fraction(sp.together(e)); poly=sp.Poly(sp.expand(n2),dP,dQ,p11,p12,p21,p22,q11,q12,q21,q22,l,k,t)
    neg=sum(1 for m,c in poly.terms() if c<0); print(name,"terms",len(poly.terms()),"neg",neg,"den",sp.factor(d2))
