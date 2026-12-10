import numpy as np
exec(open("mconvex.py").read().split("for trial")[0])
rng=np.random.default_rng(21)
params=[(0.01,0.01,0.7),(0.01,0.5,0.01),(2,0.1,0.01),(1,1,1.5)]+[tuple(rng.uniform([.05,.05,.02],[1.5,1.5,1.5])) for _ in range(4)]
for a,b,phi in params:
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    def Z(k):
        M=np.eye(2)
        for ki in k: M=M@np.diag([np.exp(a*ki),np.exp(-a*ki)])@B
        return np.trace(M)
    tot=f_mm=f_all=f_w=0
    for n in range(3,8):
        for m in range(2,12):
            if n+m>15: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                z=Z(k); tot+=1; M,mn=max(k),min(k)
                s_mm=s_all=s_w=0.0
                for i in range(n):
                    for j in range(n):
                        if k[i]<k[j]+2: continue
                        k2=list(k); k2[i]-=1; k2[j]+=1; d=Z(k2)-z
                        s_all+=d; s_w+=d*(k[i]-k[j]-1)
                        if k[i]==M and k[j]==mn: s_mm+=d
                tol=1e-12*z
                f_mm+=s_mm>tol; f_all+=s_all>tol; f_w+=s_w>tol
    print(f"a={a:.2f} b={b:.2f} phi={phi:.2f}: uneven {tot}; average increases for  max->min pairs: {f_mm}, all gap>=2 pairs: {f_all}, gap-weighted: {f_w}")
