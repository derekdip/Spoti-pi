"""Is a pair doubly positive at Christoffel-tree levels?  Standard pairs (X,Y) -> (X,XY),(XY,Y).
Y is 'nonneg in an eigenbasis of X' iff M=U^T Y U has M_ii>=0 and a sign vector s with s_i s_j M_ij>=0
(balanced sign pattern).  Test both directions, depth<=D."""
import numpy as np, itertools, sys
def eig(X):
    w,V=np.linalg.eig(X); i=np.argsort(-w.real); return V[:,i].real
def nonneg_in(Y,X,tol=1e-10):
    U=eig(X); M=np.linalg.solve(U,Y@U); M=M/np.abs(M).max(); d=len(M)
    if (np.diag(M)< -tol).any(): return False
    for s in itertools.product((1,-1),repeat=d-1):
        s=np.array((1,)+s); 
        if (np.outer(s,s)*M>=-tol).all(): return True
    return False
def gen(kind,d,rng):
    if kind=='a':
        A=np.diag(np.exp(rng.normal(0,1.5,d))); G=np.exp(rng.normal(0,1.5,(d,d))); B=G@G.T
    else:
        G=np.exp(rng.normal(0,1.5,(d,d))); H=np.exp(rng.normal(0,1.5,(d,d))); A=G@G.T; B=H@H.T
    return A/np.trace(A),B/np.trace(B)
if __name__=="__main__":
  D=int(sys.argv[1]); rng=np.random.default_rng(0)
  for kind in 'ap':
    for d in (3,4):
      stats={}
      for t in range(300):
          A,B=gen(kind,d,rng); front=[(A,B,'')]
          for depth in range(D+1):
              ok=all(nonneg_in(Y,X) and nonneg_in(X,Y) for X,Y,_ in front)
              stats.setdefault(depth,[0,0]); stats[depth][0]+=ok; stats[depth][1]+=1
              front=[c for X,Y,p in front for c in ((X,X@Y,p+'L'),(X@Y,Y,p+'R'))]
      print(kind,d,{k:f"{v[0]}/{v[1]}" for k,v in stats.items()},flush=True)
  