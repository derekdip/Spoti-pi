import numpy as np, itertools
exec(open('multimod.py').read().split("def moves")[0])
def test(A,B,N):
    e=np.eye(N,dtype=int); F=[e[i]-e[(i+1)%N] for i in range(N)]
    stats={}  # classify by whether moves overlap (adjacent) or disjoint
    for x in itertools.product([0,1],repeat=N):
        x=np.array(x)
        for i in range(N):
            for j in range(i+1,N):
                v,w=F[i],F[j]; pts=[x+v,x+w,x+v+w]
                if any(((p<0)|(p>1)).any() for p in pts): continue
                d=f(x+v,A,B)+f(x+w,A,B)-f(x,A,B)-f(x+v+w,A,B)
                gap=min((j-i)%N,(i-j)%N); key='adjacent' if gap==1 else 'disjoint'
                s=stats.setdefault(key,[0,0,0]); s[0]+=1; s[1]+= d< -1e-9*abs(f(x,A,B)); s[2]+= d>1e-9*abs(f(x,A,B))
    return stats
for trial in range(5):
    A=spd(rng.uniform(.2,1.5),0); B=spd(rng.uniform(.2,1.5),rng.uniform(0.1,1.4))
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    print(f"crossing mu={mu:.3f}", "{kind:[count, negative, positive]}", test(A,B,8))
