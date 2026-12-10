"""Exact check of the displayed certificate for Prop. star (paper): with det P=dP, det Q=dQ,
RHS-LHS = (4-mu)/(lambda^2 p^2 p22 q22) * Pi /(p22 q22) ... prefactor determined and verified here."""
import sympy as sp
l,p,r=sp.symbols('lambda p r',positive=True)
p12,p21,p22,q12,q21,q22,dP,dQ=sp.symbols('p12 p21 p22 q12 q21 q22 dP dQ',positive=True)
q=(1+r**2)/p
A=sp.Matrix([[l,0],[0,1/l]]); B=sp.Matrix([[p,r],[r,q]])
P=sp.Matrix([[(dP+p12*p21)/p22,p12],[p21,p22]]); Q=sp.Matrix([[(dQ+q12*q21)/q22,q12],[q21,q22]])
T=lambda X,Y:(P*X*Q*Y).trace()
diff=T(A*B,B*A)*T(B*A,A*B)-T(B*A,B*A)*T(A*B,A*B)
mu=(A.trace()**2+B.trace()**2+(A*B).trace()**2-A.trace()*B.trace()*(A*B).trace())
Phi=lambda w1,w2: l**2*p**2*w1**2+(l**2+1)*p*r*w1*w2+(1+r**2)*w2**2
R=(2*l**4*p**2*p12*p21*q22**2+2*l**4*p**2*p22**2*q12*q21+l**4*p*r*q22**2*p22*(p12+p21)+l**4*p*r*p22**2*q22*(q12+q21)
   +l**4*r**2*p22**2*q22**2+l**2*p*r*q22**2*p22*(p12+p21)+l**2*p*r*p22**2*q22*(q12+q21)+2*l**2*r**2*p22**2*q22**2+r**2*p22**2*q22**2)
Pi=(dP*p22**2*Phi(q12,q22)*Phi(q21,q22)+dQ*q22**2*Phi(p12,p22)*Phi(p21,p22)
    +dP*dQ*(l**4*p**4*(dP*q22**2+dQ*p22**2)+p**2*R))
ratio=sp.simplify(sp.together(diff/((4-mu)*Pi)))
print("(RHS-LHS)/((4-mu)*Pi) =",sp.factor(ratio))
# paper display (det P = det Q = 1)
Phd=(p22**2*Phi(q12,q22)*Phi(q21,q22)+q22**2*Phi(p12,p22)*Phi(p21,p22)+l**4*p**4*(q22**2+p22**2)
 +p**2*(2*l**4*p**2*(p12*p21*q22**2+p22**2*q12*q21)+(l**4+l**2)*p*r*p22*q22*(q22*(p12+p21)+p22*(q12+q21))
 +(l**4+2*l**2+1)*r**2*p22**2*q22**2))
print("paper display matches (dP=dQ=1):",sp.simplify(Pi.subs({dP:1,dQ:1})-Phd)==0)
