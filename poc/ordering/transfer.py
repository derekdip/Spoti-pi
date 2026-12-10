import numpy as np, itertools
exec(open('mconvex.py').read().split("for trial")[0])
for trial in range(8):
    a=rng.uniform(.1,1.5); b=rng.uniform(.1,1.5); phi=rng.uniform(.05,1.5)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])
    A=np.diag([np.exp(a),np.exp(-a)]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    x_,y_,z_=np.trace(A),np.trace(B),np.trace(A@B); mu=x_*x_+y_*y_+z_*z_-x_*y_*z_
    def Z(k):
        M=np.eye(2)
        for ki in k: M=M@np.diag([np.exp(a*ki),np.exp(-a*ki)])@B
        return np.trace(M)
    tot=f_any=f_maxmin=f_adj=0
    for n in range(2,8):
        for m in range(2,13):
            if n+m>16: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                tot+=1; z0=Z(k)*(1+1e-12)
                cand=[(i,j) for i in range(n) for j in range(n) if k[i]>=k[j]+2]
                def ok(i,j):
                    k2=list(k); k2[i]-=1; k2[j]+=1; return Z(k2)<=z0
                f_any+= not any(ok(i,j) for i,j in cand)
                f_maxmin+= not any(ok(i,j) for i,j in cand if k[i]==max(k) and k[j]==min(k))
                f_adj+= not any(ok(i,j) for i,j in cand if (i-j)%n in (1,n-1))
    print(f"mu={mu:7.3f} uneven compositions {tot}: no improving transfer: any-pair {f_any}, max->min {f_maxmin}, neighbours-only {f_adj}")
