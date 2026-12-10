import sympy as sp
l,k,a=sp.symbols('lambda kappa alpha',positive=True)
A0=sp.diag(l,1/l)
V=sp.Matrix([[1,a],[-a,-1]])        # columns: att_B=(1,-a), rep_B=(a,-1)
B0=sp.simplify(V*sp.diag(k,1/k)*V.inv())
G=sp.Matrix([[a,0],[-1,1]])          # cone K between rep_B ray (a,-1) and e2 ray
A=sp.simplify(G.inv()*A0*G); B=sp.simplify(G.inv()*B0*G)
print("A=",A); print("B=",B)
x,y,z=A.trace(),B.trace(),(A*B).trace()
print("mu-4 =",sp.factor(sp.simplify(x**2+y**2+z**2-x*y*z-4)))
print("z - xy/2 =",sp.factor(sp.simplify(z-x*y/2)))
