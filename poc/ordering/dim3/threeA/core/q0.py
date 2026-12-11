import sympy as sp
a,b,X,Yv,x,y=sp.symbols('a b X Y x y',positive=True)
Q0=(X**2*Yv**2*a*b + X**2*Yv*a**4*b + X**2*Yv*b + X**2*a**3*b + X*Yv**2*a*b**4 + X*Yv**2*a - 2*X*Yv*a**4*b**2 - 2*X*Yv*a**2*b**4 - 4*X*Yv*a**2*b**2 - 2*X*Yv*a**2 - 2*X*Yv*b**2 + X*a**3*b**4 + X*a**3 + Yv**2*a*b**3 + Yv*a**4*b**3 + Yv*b**3 + a**3*b**3)
q=sp.expand(Q0.subs({X:b*x,Yv:a*y})/(a**3*b**3))
print(sp.collect(q,[x,y]))
