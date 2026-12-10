import sympy as sp
L,K,w=sp.symbols('L K w',positive=True); l,k=1+L,1+K
A=sp.Matrix([[l,0],[1,1/l]]); B=sp.Matrix([[k,w],[0,1/k]])
x,y,z=A.trace(),B.trace(),(A*B).trace()
m4=sp.factor(sp.together(x**2+y**2+z**2-x*y*z-4)); print("mu-4 =",m4)
print("z-xy/2 =",sp.factor(sp.together(z-x*y/2)))
