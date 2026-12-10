import numpy as np
exec(open("mconvex.py").read().split("for trial")[0])
rng=np.random.default_rng(5)
for trial in range(4):
    a=rng.uniform(.05,1.5); b=rng.uniform(.1,1.5); phi=rng.uniform(.02,1.5)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])
    B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    def Z(k):
        M=np.eye(2)
        for ki in k: M=M@np.diag([np.exp(a*ki),np.exp(-a*ki)])@B
        return np.trace(M)
    pairs=bad=0; ex=[]
    for n in range(2,8):
        for m in range(2,13):
            if n+m>15: continue
            for k in comps(m,n):
                for i in range(n):
                    for j in range(n):
                        if k[i]!=max(k) or k[j]!=min(k) or k[i]<k[j]+2: continue
                        pairs+=1; k2=list(k); k2[i]-=1; k2[j]+=1
                        if Z(k2)>Z(k)*(1+1e-12): bad+=1; len(ex)<3 and ex.append((k,i,j))
    print(f"a={a:.2f} phi={phi:.2f}: max->min pairs {pairs}, increasing {bad}", ex)
