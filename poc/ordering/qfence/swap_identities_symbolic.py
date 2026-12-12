import sympy as sp
x,y,S,q=sp.symbols('x y S q')
# symbolic powers: B^j = [[1, S*(1-y^j)/(1-y)],[0, y^j]] with y^j a free symbol
def Bpow(Y): return sp.Matrix([[1, S*(1-Y)/(1-y)],[0, Y]])
A=sp.Matrix([[x,0],[1,1]]); B=Bpow(y)
c=(1-x)*(1-y); T=S-c
U,V,W=sp.symbols('U V W')   # U=y^b, V=y^(a-1), W=y^k  (a = b+1+j, so y^(a-b-1) = V*y/U... keep a-1 general)
br=lambda Y: (1-Y)/(1-y)    # [j]_y with y^j = Y
# three A's: cyclic word  A B^a A B^b A B^k  -> move one B from gap a to gap b:  A B^(a-1) A B^(b+1) A B^k
def tr3(Ya,Yb,Yk): return (A*Bpow(Ya)*A*Bpow(Yb)*A*Bpow(Yk)).trace()
# y^a = V*y, y^(b+1) = U*y
d = tr3(V, U*y, W) - tr3(V*y, U, W)
# claim: d = S*T * y^b * [a-b-1]_y * tr(A B^k), and y^b [a-b-1]_y = (y^b - y^(a-1))/(1-y) = (U - V)/(1-y)
claim = S*T*(U-V)/(1-y) * (A*Bpow(W)).trace()
print('three-A identity, symbolic in all gap lengths:', sp.simplify(d-claim)==0)
# two A's
d2=(A*Bpow(V)*A*Bpow(U*y)).trace()-(A*Bpow(V*y)*A*Bpow(U)).trace()
print('two-A identity:', sp.simplify(d2 - S*T*(U-V)/(1-y))==0)
# q-specialisation of the MGO pair
print('MGO = normal form at x=y=q, S=1-q+q^2:  T =', sp.factor(T.subs({x:q,y:q,S:1-q+q**2})))
qb=lambda j: sum(q**i for i in range(j))
ok=all(all(c>=0 for c in sp.Poly(sp.expand((1-q+q**2)*qb(j)),q).all_coeffs()) for j in range(2,40))
print('(1-q+q^2)[j]_q in N[q] for 2<=j<40:',ok, '  j=1 gives', 1-q+q**2)
