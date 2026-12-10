import sympy as sp
l,p,r=sp.symbols('lambda p r',positive=True)
dP,dQ=sp.symbols('dP dQ',nonnegative=True)
q=(1+r**2)/p
A=sp.Matrix([[l,0],[0,1/l]]); B=sp.Matrix([[p,r],[r,q]])
p11,p12,p21,p22,q11,q12,q21,q22=sp.symbols('p11 p12 p21 p22 q11 q12 q21 q22',nonnegative=True)
P=sp.Matrix([[p11,p12],[p21,p22]]); Q=sp.Matrix([[q11,q12],[q21,q22]])
AB,BA=A*B,B*A
T=lambda X,Y:(P*X*Q*Y).trace()
diff=sp.together(T(AB,BA)*T(BA,AB)-T(BA,BA)*T(AB,AB))
num,den=sp.fraction(diff)
num=sp.cancel(num/(r**2*(l-1)**2*(l+1)**2))
# eliminate p11,q11 via determinants (p22,q22>0 generic; multiply through)
num2=sp.expand(num.subs({p11:(dP+p12*p21)/p22, q11:(dQ+q12*q21)/q22})*p22**2*q22**2)
poly=sp.Poly(num2, dP,dQ,p12,p21,p22,q12,q21,q22,l,p,r)
neg=[(m,c) for m,c in poly.terms() if c<0]
print("terms:",len(poly.terms()),"negative coefficients:",len(neg))
# check each monomial contains dP or dQ
print("monomials without dP,dQ:",sum(1 for m,c in poly.terms() if m[0]==0 and m[1]==0))
# strictness: restriction to p12=p21=q12=q21=0, dP=dQ=1 must be a nonzero poly with positive coeffs in p22,q22,l,p,r
rest=sp.expand(num2.subs({p12:0,p21:0,q12:0,q21:0,dP:1,dQ:1}))
print("restricted:",sp.factor(rest))
