import numpy as np, itertools
exec(open("mconvex.py").read().split("for trial")[0])
rng=np.random.default_rng(11); agree=tot=0
for trial in range(4):
    a=rng.uniform(.05,1.5); b=rng.uniform(.1,1.5); phi=rng.uniform(.02,1.5); lam=np.exp(a)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    Ad=lambda c: np.diag([lam**c,lam**-c])
    def Z(k):
        M=np.eye(2)
        for ki in k: M=M@Ad(ki)@B
        return np.trace(M)
    def seg(k,start,end):  # product B A^{k_{start+1}} B ... A^{k_{end-1}} B  (cyclic, start->end clockwise)
        n=len(k); M=B.copy(); t=(start+1)%n
        while t!=end: M=M@Ad(k[t])@B; t=(t+1)%n
        return M
    for n in range(3,7):
        for m in range(2,10):
            for k in comps(m,n):
                for i in range(n):
                    for j in range(n):
                        if k[i]<k[j]+2: continue
                        P=seg(k,i,j); Q=seg(k,j,i); D=k[i]-k[j]
                        crit= P[1,0]*Q[0,1] <= lam**(2*(D-1))*P[0,1]*Q[1,0]
                        k2=list(k); k2[i]-=1; k2[j]+=1; real= Z(k2)<=Z(k)
                        tot+=1; agree+= crit==real
print("criterion agrees with direct computation:",agree,"/",tot)
