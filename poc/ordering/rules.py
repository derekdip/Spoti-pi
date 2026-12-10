import numpy as np, itertools
exec(open("mconvex.py").read().split("for trial")[0])
rng=np.random.default_rng(7)
def dist(i,j,n): return min((i-j)%n,(j-i)%n)
def rules(k):
    n=len(k); M,mn=max(k),min(k); I=[i for i in range(n) if k[i]==M]; J=[j for j in range(n) if k[j]==mn]
    pairs=[(i,j) for i in I for j in J]
    nb=lambda x:k[(x-1)%n]+k[(x+1)%n]
    out={}
    out['closest']=[min(pairs,key=lambda p:dist(*p,n))]
    out['farthest']=[max(pairs,key=lambda p:dist(*p,n))]
    out['least-sandwiched j, most-sandwiched i']=[max(pairs,key=lambda p:(nb(p[0])-nb(p[1]), -dist(*p,n)))]
    out['j least sandwiched (any i closest)']=[min(pairs,key=lambda p:(nb(p[1]),dist(*p,n)))]
    out['max neighbour-gap: nb(i)-nb(j)']=[max(pairs,key=lambda p:nb(p[0])-nb(p[1]))]
    return out
stats={}
for trial in range(5):
    a=rng.uniform(.05,1.5); b=rng.uniform(.1,1.5); phi=rng.uniform(.02,1.5)
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]]); B=R@np.diag([np.exp(b),np.exp(-b)])@R.T
    def Z(k):
        M_=np.eye(2)
        for ki in k: M_=M_@np.diag([np.exp(a*ki),np.exp(-a*ki)])@B
        return np.trace(M_)
    for n in range(3,8):
        for m in range(2,12):
            if n+m>15: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                z0=Z(k)*(1+1e-12)
                for name,ps in rules(k).items():
                    i,j=ps[0]; k2=list(k); k2[i]-=1; k2[j]+=1
                    s=stats.setdefault(name,[0,0]); s[0]+=1; s[1]+= Z(k2)>z0
for name,(t,f) in stats.items(): print(f"{name:45s} fails {f}/{t}")
