# Is f(x)=tr(M_{x1}...M_{xN}) (M0=A, M1=B) multimodular on {0,1}^N for crossing pairs (SPD), anti-multimodular for co-parallel?
import numpy as np, itertools
rng=np.random.default_rng(1)
def spd(a,phi):
    R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]]); return R@np.diag([np.exp(a),np.exp(-a)])@R.T
def coparallel(a,b,d):
    # hyperbolics with disjoint coherently oriented axes: A diag, B = conj of diag by translation-ish
    A=np.diag([np.exp(a),np.exp(-a)])
    T=np.array([[np.cosh(d),np.sinh(d)],[np.sinh(d),np.cosh(d)]]); R=np.array([[0,-1],[1,0]])  # rotate axis 90deg then push
    Bm=T@R@np.diag([np.exp(b),np.exp(-b)])@np.linalg.inv(R)@np.linalg.inv(T); return A,Bm
def f(x,A,B):
    M=np.eye(2)
    for c in x: M=M@(B if c else A)
    return np.trace(M)
def moves(N):
    F=[]; e=np.eye(N,dtype=int)
    F.append(-e[0]); F+= [e[i]-e[i+1] for i in range(N-1)]; F.append(e[N-1]); return F
def test(A,B,N,sign):
    F=moves(N); viol=0; tot=0
    for x in itertools.product([0,1],repeat=N):
        x=np.array(x)
        for i in range(len(F)):
            for j in range(i+1,len(F)):
                v,w=F[i],F[j]
                pts=[x+v,x+w,x+v+w]
                if any(((p<0)|(p>1)).any() for p in pts): continue
                tot+=1
                d=f(x+v,A,B)+f(x+w,A,B)-f(x,A,B)-f(x+v+w,A,B)
                if sign*d < -1e-9*max(1,abs(f(x,A,B))): viol+=1
    return viol,tot
for trial in range(6):
    A=spd(rng.uniform(.2,1.5),0); B=spd(rng.uniform(.2,1.5),rng.uniform(0.1,1.4))
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    print(f"crossing mu={mu:.3f}", "N=7 multimodular violations:",test(A,B,7,+1))
for trial in range(4):
    A,B=coparallel(rng.uniform(.2,1.5),rng.uniform(.2,1.5),rng.uniform(.3,1.5))
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    print(f"coparallel mu={mu:.3f} z={z:.2f}", "N=7 anti-multimodular violations:",test(A,B,7,-1))
