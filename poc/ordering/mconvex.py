# Z(k)=tr(A^{k1} B A^{k2} B ... A^{kn} B), A=diag(lam,1/lam), B SPD positive entries (crossing case).
# (1) M-convex exchange: for x,y (same sum), i with x_i>y_i: exists j with x_j<y_j: Z(x)+Z(y) >= Z(x-e_i+e_j)+Z(y+e_i-e_j)
# (2) local optimality of mechanical k under unit transfers
import numpy as np, itertools
rng=np.random.default_rng(2)
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
for trial in range(6):
    a=rng.uniform(.1,1.5); b=rng.uniform(.1,1.5); phi=rng.uniform(.05,1.5)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])
    A=np.diag([np.exp(a),np.exp(-a)]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    x_,y_,z_=np.trace(A),np.trace(B),np.trace(A@B); mu=x_*x_+y_*y_+z_*z_-x_*y_*z_
    def Z(k):
        M=np.eye(2)
        for ki in k: M=M@np.diag([np.exp(a*ki),np.exp(-a*ki)])@B
        return np.trace(M)
    fail=tot=0; locfail=0; loctot=0
    for n,m in [(3,5),(4,4),(4,6),(5,5),(5,7),(6,4)]:
        C=list(comps(m,n)); Zc={k:Z(k) for k in C}
        for xk in C:
            for yk in C:
                for i in range(n):
                    if xk[i]<=yk[i]: continue
                    tot+=1; ok=False
                    for j in range(n):
                        if xk[j]>=yk[j]: continue
                        x2=list(xk); x2[i]-=1; x2[j]+=1; y2=list(yk); y2[i]+=1; y2[j]-=1
                        if Zc[xk]+Zc[yk] >= Zc[tuple(x2)]+Zc[tuple(y2)]-1e-9*Zc[xk]: ok=True; break
                    fail+= not ok
        k0=mech(m,n)
        for i in range(n):
            for j in range(n):
                if i==j or k0[i]==0: continue
                k2=list(k0); k2[i]-=1; k2[j]+=1; loctot+=1
                locfail+= Z(tuple(k2)) < Z(k0)-1e-9*Z(k0)
    print(f"mu={mu:7.3f}  M-convex exchange failures {fail}/{tot}   christoffel local-opt failures {locfail}/{loctot}")
