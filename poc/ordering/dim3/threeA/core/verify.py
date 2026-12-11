import numpy as np, mpmath as m
m.mp.dps=80
v=np.load("dnnexact_best.npy"); print("params",v.tolist())
def build(s,rho):
    S=[m.e**m.mpf(float(x)) for x in s]; r=[m.mpf(float(x)) for x in rho]
    R=m.matrix([[1,r[0],r[1]],[r[0],1,r[2]],[r[1],r[2],1]]); D=m.diag(S); return D*R*D, R
P,RP=build(v[0:3],v[3:6]); Q,RQ=build(v[6:9],v[9:12])
tr=lambda X: sum(X[i,i] for i in range(3))
print("det RP",m.det(RP),"det RQ",m.det(RQ))
print("eig P",m.eigsy(P)[0].T); print("eig Q",m.eigsy(Q)[0].T)
print("min entries P,Q", min(P[i,j] for i in range(3) for j in range(3)), min(Q[i,j] for i in range(3) for j in range(3)))
a=tr(P*Q*P*P*Q*Q); b=tr(P*Q*P*Q*P*Q)
print("tr(PQP^2Q^2) =",m.nstr(a,20)); print("tr((PQ)^3)   =",m.nstr(b,20)); print("diff/b",m.nstr((a-b)/b,10))
