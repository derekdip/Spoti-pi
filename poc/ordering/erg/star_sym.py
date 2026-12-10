import sympy as sp
l,p,r=sp.symbols('lambda p r',positive=True)
q=(1+r**2)/p
A=sp.Matrix([[l,0],[0,1/l]]); B=sp.Matrix([[p,r],[r,q]])
P=sp.Matrix(2,2,sp.symbols('p11 p12 p21 p22',nonnegative=True))
Q=sp.Matrix(2,2,sp.symbols('q11 q12 q21 q22',nonnegative=True))
AB,BA=A*B,B*A
T=lambda X,Y:(P*X*Q*Y).trace()
diff=sp.expand(sp.together(T(AB,BA)*T(BA,AB)-T(BA,BA)*T(AB,AB)))
num,den=sp.fraction(sp.together(diff))
num=sp.factor(num); print("denominator:",sp.factor(den))
print("numerator factored:"); print(num)
