import numpy as np, mpmath as m, sys
m.mp.dps=60
v=np.load(sys.argv[1])
def build(s,rho):
    S=[m.e**m.mpf(float(x)) for x in s]; r=[m.mpf(float(x)) for x in rho]
    R=m.matrix([[1,r[0],r[1]],[r[0],1,r[2]],[r[1],r[2],1]]); return m.diag(S)*R*m.diag(S), R
P,RP=build(v[0:3],v[3:6]); N,RN=build(v[6:9],v[9:12])
print("rhoP",np.round(v[3:6],6),"rhoN",np.round(v[9:12],6),"detRP",m.nstr(m.det(RP),5),"detRN",m.nstr(m.det(RN),5))
X=N*P*N*P; Y=P*N
W=[[X[i,j]*Y[j,i] for j in range(3)] for i in range(3)]
x=[m.mpf(0)]*3
for it in range(200):  # Newton on f with x[2]=0 fixed
    def g(x): return [sum(W[i][k]*m.e**(x[k]-x[i]) for i in range(3))-sum(W[k][j]*m.e**(x[j]-x[k]) for j in range(3)) for k in range(3)]
    gv=g(x)
    J=m.matrix(2,2); h=m.mpf(10)**-30
    for a in range(2):
        xp=list(x); xp[a]+=h; gp=g(xp)
        for b in range(2): J[b,a]=(gp[b]-gv[b])/h
    st=m.lu_solve(J,m.matrix([-gv[0],-gv[1]]))
    x[0]+=st[0]; x[1]+=st[1]
    if max(abs(t) for t in gv)<m.mpf(10)**-40: break
print("balance residual",m.nstr(max(abs(t) for t in g(x)),5))
Dl=m.diag([m.e**(t/2) for t in x]); Di=m.diag([m.e**(-t/2) for t in x])
Pb=Dl*P*Dl; Nb=Di*N*Di
S=(Pb*Nb+Nb*Pb)/2; ev=sorted(m.eigsy(S)[0]); tr=sum(S[i,i] for i in range(3))
print("(lam1+lam2)/tr =",m.nstr((ev[0]+ev[1])/tr,15),"  scale-free:",m.nstr((ev[0]+ev[1])/(abs(ev[0])+abs(ev[1])),15),"eigs",[m.nstr(e,6) for e in ev])
tr3=lambda A: sum(A[i,i] for i in range(3))
print("core gap rel (original)",m.nstr((tr3(P*N*P*P*N*N)-tr3(P*N*P*N*P*N))/tr3(P*N*P*N*P*N),10))
