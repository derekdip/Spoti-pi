import sympy as sp
x,y,S,X,Y=sp.symbols('x y S X Y',positive=True)   # X=x^r, Y=y^r
rx=(1-X)/(1-x); ry=(1-Y)/(1-y)                     # [r]_x, [r]_y
A=sp.Matrix([[x,0],[1,1]]); B=sp.Matrix([[1,S],[0,y]])
Ar=sp.Matrix([[X,0],[rx,1]]); Br=sp.Matrix([[1,S*ry],[0,Y]])
c=(1-x)*(1-y); T=S-c
K=A*B-B*A
Lam=-Ar*K*Br/(T*S)
def coeffs(N):  # tr(N Z) with Z=[[z11,S*zh12],[z21,z22]] -> (z11,zh12,z21,z22)
    return [sp.factor(sp.simplify(e)) for e in (N[0,0],S*N[1,0],N[0,1],N[1,1])]
rx1=(1-X*x)/(1-x); ry1=(1-Y*y)/(1-y)               # [r+1]
EA=coeffs(A*Lam*A-x*Lam)
EB=coeffs(B*Lam*B-y*Lam)
GB=coeffs(B*A*Lam*B*A-x*y*Lam)
print('EA',[sp.simplify(a-b) for a,b in zip(EA,[x*X*ry, S*ry*rx1, 0, ry])])
print('EB',[sp.simplify(a-b) for a,b in zip(EB,[rx, 0, S*rx*ry1, y*Y*rx])])
print('GB',GB)
print('Q(B^r A^r)',sp.factor(sp.simplify((Lam).trace())))
X1,Y1=rx1,ry1
claim=[S*X1*Y1 + x*(rx + X*Y1), S*y*X1*Y1, S*X1*Y1, y*(ry + Y*X1)]
print('GBcheck',[sp.simplify(a-b) for a,b in zip(GB,claim)])
print('base A',sp.simplify((Lam*A).trace()-rx1*ry),'base B',sp.simplify((Lam*B).trace()-rx*ry1),'base I',sp.simplify(Lam.trace()-rx*ry))
