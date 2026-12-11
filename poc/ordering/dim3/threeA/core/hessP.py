import numpy as np, itertools
rng=np.random.default_rng(9)
D=lambda P,N: np.trace(P@N@P@P@N@N)-np.trace(np.linalg.matrix_power(P@N,3))
basis=[]
for i,j in itertools.combinations_with_replacement(range(3),2):
    E=np.zeros((3,3));E[i,j]=E[j,i]=1;basis.append(E)
def hess(N,h=1e-3):
    I=np.eye(3);n=len(basis);H=np.zeros((n,n))
    # D(I+V) cubic with zero value & (check) zero grad at V=0: H from polarization of quadratic part
    def q(V): # exact quadratic part via cubic interpolation: f(h)=q h^2 + r h^3 (+ g h)
        f1,f2,fm=D(I+h*V,N),D(I+2*h*V,N),D(I-h*V,N)
        return (f1+fm)/(2*h*h)
    for a in range(n):
        for b in range(n):
            H[a,b]=(q(basis[a]+basis[b])-q(basis[a]-basis[b]))/4
    return H
grad=lambda N:max(abs((D(np.eye(3)+1e-6*E,N)-D(np.eye(3)-1e-6*E,N))/2e-6) for E in basis)
mn=np.inf;gm=0
for t in range(3000):
    X=rng.normal(size=(3,3))*np.exp(rng.normal(size=(3,3)));N=X@X.T;N/=np.trace(N)
    H=hess(N);mn=min(mn,np.linalg.eigvalsh(H)[0]/np.abs(H).max());gm=max(gm,grad(N))
print("max |grad| at P=I:",gm,"  min normalized Hessian eig:",mn)
