import sympy as sp
L,K,w=sp.symbols('L K w',positive=True); l,k=1+L,1+K
dP,dQ=sp.symbols('dP dQ',nonnegative=True)
A=sp.Matrix([[l,0],[1,1/l]]); B=sp.Matrix([[k,w],[0,1/k]])
p11,p12,p21,p22,q11,q12,q21,q22=sp.symbols('p11 p12 p21 p22 q11 q12 q21 q22',nonnegative=True)
P=sp.Matrix([[p11,p12],[p21,p22]]); Q=sp.Matrix([[q11,q12],[q21,q22]])
AB,BA=A*B,B*A; T=lambda X,Y:(P*X*Q*Y).trace()
num,den=sp.fraction(sp.together(T(BA,BA)*T(AB,AB)-T(AB,BA)*T(BA,AB)))   # LHS-RHS
print("den:",sp.factor(den))
fl=sp.factor_list(sp.expand(num)); print("const",fl[0]); 
big=max(fl[1],key=lambda fe: len(sp.Poly(fe[0]).terms()))[0]
print("small factors:",[ (f,e) for f,e in fl[1] if f!=big])
for elim in ('11','22'):
    sub={p11:(dP+p12*p21)/p22, q11:(dQ+q12*q21)/q22} if elim=='11' else {p22:(dP+p12*p21)/p11, q22:(dQ+q12*q21)/q11}
    n2,d2=sp.fraction(sp.together(big.subs(sub)))
    gens=(dP,dQ,p12,p21,p22,q12,q21,q22,L,K,w) if elim=='11' else (dP,dQ,p12,p21,p11,q12,q21,q11,L,K,w)
    poly=sp.Poly(sp.expand(n2),*gens); cs=[c for m,c in poly.terms()]
    print("elim",elim,"terms",len(cs),"neg",sum(1 for c in cs if c<0),"no-dP/dQ",sum(1 for m,c in poly.terms() if m[0]==0 and m[1]==0),"den",sp.factor(d2))
