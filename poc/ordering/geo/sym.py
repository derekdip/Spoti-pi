import sympy as sp
a11,a12,a21,b11,b12,b21=sp.symbols('a11 a12 a21 b11 b12 b21')
# generic SL2 via parameters: A=[[a11,a12],[a21,(1+a12*a21)/a11]], same for B
A=sp.Matrix([[a11,a12],[a21,(1+a12*a21)/a11]]); B=sp.Matrix([[b11,b12],[b21,(1+b12*b21)/b11]])
Ai,Bi=A.inv(),B.inv()
M={'a':A,'A':Ai,'b':B,'B':Bi}
x,y,z=sp.symbols('x y z')
def tr(w):
    P=sp.eye(2)
    for c in w: P=P*M[c]
    return sp.simplify(P.trace())
X,Y,Z=tr('a'),tr('b'),tr('ab')
def in_xyz(expr):
    # express via ansatz polynomial in x,y,z up to degree 6 by solving linear system on random points
    import itertools, random
    mons=[x**i*y**j*z**k for i in range(7) for j in range(7) for k in range(7) if i+j+k<=7]
    cs=sp.symbols('c0:%d'%len(mons)); eqs=[]
    random.seed(1)
    vals=[]
    for _ in range(len(mons)+20):
        sub={a11:sp.Rational(random.randint(2,9),random.randint(1,5)),a12:sp.Rational(random.randint(1,9),random.randint(1,5)),a21:sp.Rational(random.randint(1,9),random.randint(1,5)),
             b11:sp.Rational(random.randint(2,9),random.randint(1,5)),b12:sp.Rational(random.randint(1,9),random.randint(1,5)),b21:sp.Rational(random.randint(1,9),random.randint(1,5))}
        xv,yv,zv=X.subs(sub),Y.subs(sub),Z.subs(sub)
        eqs.append(sum(c*m.subs({x:xv,y:yv,z:zv}) for c,m in zip(cs,mons))-expr.subs(sub))
    sol=sp.solve(eqs,cs,dict=True)[0]
    return sp.factor(sp.expand(sum(sol.get(c,0)*m for c,m in zip(cs,mons))))
mu=x**2+y**2+z**2-x*y*z
for w,C in [('ABabab','ab'),('AbaabaB','aab'),('ABabbab','abb')]:
    d=in_xyz(tr(w)-tr(C))
    print(w,"- tr",C,"=",d)
    print("   factor check vs (mu-2):",sp.factor(sp.expand(d)), " ; with mu:", sp.simplify(d.subs(z,z)))
print("tr[A,B] =",in_xyz(tr('ABab')))
