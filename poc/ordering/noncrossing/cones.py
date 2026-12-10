import sympy as sp, sys
l,k,a=sp.symbols('lambda kappa alpha',positive=True)
dP,dQ=sp.symbols('dP dQ',nonnegative=True)
A0=sp.diag(l,1/l); V=sp.Matrix([[1,a],[-a,-1]]); B0=sp.simplify(V*sp.diag(k,1/k)*V.inv())
attB=sp.Matrix([1,-a]); repB=sp.Matrix([a,-1]); attA=sp.Matrix([1,0]); repA=sp.Matrix([0,1])
cones={'attB-repA':(attB,repA),'repB-attA':(repB,attA),'attB-attA':(attB,attA),'repB-repA':(repB,repA)}
name=sys.argv[1]; c1,c2=cones[name]; G=sp.Matrix.hstack(c1,c2)
A=sp.simplify(G.inv()*A0*G); B=sp.simplify(G.inv()*B0*G)
print(name,"A=",A,"B=",B)
p11,p12,p21,p22,q11,q12,q21,q22=sp.symbols('p11 p12 p21 p22 q11 q12 q21 q22',nonnegative=True)
P=sp.Matrix([[p11,p12],[p21,p22]]); Q=sp.Matrix([[q11,q12],[q21,q22]])
AB,BA=A*B,B*A; T=lambda X,Y:(P*X*Q*Y).trace()
num,den=sp.fraction(sp.together(T(BA,BA)*T(AB,AB)-T(AB,BA)*T(BA,AB)))
print("den",sp.factor(den))
fl=sp.factor_list(sp.expand(num)); big=max(fl[1],key=lambda fe: sp.Poly(fe[0]).total_degree())[0]
print("small factors:",[f for f,e in fl[1] if f!=big], "const",fl[0])
e=sp.together(big.subs({p11:(dP+p12*p21)/p22, q11:(dQ+q12*q21)/q22}))
n2,d2=sp.fraction(e)
# substitute alpha = 1/(1+u)?  keep alpha in (0,1): alpha = s/(1+s)
s=sp.symbols('s',positive=True); n2=sp.expand(sp.together(n2.subs(a,s/(1+s))))
n3,d3=sp.fraction(sp.together(n2))
poly=sp.Poly(sp.expand(n3),dP,dQ,p12,p21,p22,q12,q21,q22,l,k,s)
# kappa,lambda>1: substitute l=1+L, k=1+K
L,K=sp.symbols('L K',positive=True)
n4=sp.expand(n3.subs({l:1+L,k:1+K}))
poly=sp.Poly(n4,dP,dQ,p12,p21,p22,q12,q21,q22,L,K,s)
coeffs=[c for m,c in poly.terms()]
print("terms",len(coeffs),"pos",sum(1 for c in coeffs if c>0),"neg",sum(1 for c in coeffs if c<0)); print("no-dP-dQ monomials",sum(1 for m,c in poly.terms() if m[0]==0 and m[1]==0))
