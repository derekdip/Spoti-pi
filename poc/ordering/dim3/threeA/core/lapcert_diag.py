# Dimension-free certificate search (sampled identity) for D = tr(PNP^2N^2) - tr((PN)^3), P,N DNN:
#  Gram families  sum Q_ab tr(F_a^T W F_b M) , (W,M) in {(P,L_N),(P,S_N),(N,L_P),(N,S_P),(P,N)},  L_X = Diag(X1)-X, S_X = Diag(X1)+X
#  + nonneg scalars: word traces (3,3) and graph densities sum_a X_aa Y_aa, sum_ab X_ab Y_ab (X,Y nonneg words/hadamards)
import numpy as np, cvxpy as cp, itertools, sys
rng=np.random.default_rng(0); d=int(sys.argv[1]) if len(sys.argv)>1 else 5; S=int(sys.argv[2]) if len(sys.argv)>2 else 400
def Fbasis(P,N):
    one=np.ones(len(P)); dP=np.diag(P@one); dN=np.diag(N@one)
    return [P@N, N@P, P*N, np.diag(np.diag(P@N)), P@dN, dN@P, N@dP, dP@N, dP@dN, np.diag(np.diag(P))@N, N@np.diag(np.diag(P)), P@np.diag(np.diag(N)), np.diag(np.diag(N))@P]
nF=13
def pairs(P,N):
    one=np.ones(len(P)); L=lambda X: np.diag(X@one)-X; Sg=lambda X: np.diag(X@one)+X
    return [(P,L(N)),(P,Sg(N)),(N,L(P)),(N,Sg(P)),(P,N)]
def words(P,N):
    # (1,2)-and-(2,1) degree building blocks
    return {'P':P,'N':N,'PN':P@N,'NP':N@P,'PP':P@P,'NN':N@N}
def scalars(P,N):
    out=[np.trace(P@P@P@N@N@N), np.trace(P@N@P@P@N@N), np.trace(P@N@P@N@P@N)]
    # graph densities: sum_ab X_ab Y_ab Z_ab... with total degree (3,3) built from small words
    W={'P':P,'N':N,'PN':P@N,'NP':N@P,'PP':P@P,'NN':N@N,'PNP':P@N@P,'NPN':N@P@N,'PPN':P@P@N,'NPP':N@P@P,'PNN':P@N@N,'NNP':N@N@P,'PPNN':P@P@N@N,'PNPN':P@N@P@N}
    deg={k:(k.count('P'),k.count('N')) for k in W}
    keys=list(W)
    for a,b in itertools.combinations_with_replacement(keys,2):
        if tuple(x+y for x,y in zip(deg[a],deg[b]))==(3,3):
            out.append(np.sum(W[a]*W[b]))                 # sum_ij X_ij Y_ij
            out.append(np.sum(np.diag(W[a])*np.diag(W[b])))  # sum_i X_ii Y_ii
    for a,b,c in itertools.combinations_with_replacement(keys,3):
        if tuple(x+y+z for x,y,z in zip(deg[a],deg[b],deg[c]))==(3,3):
            out.append(np.sum(W[a]*W[b]*W[c])); out.append(np.sum(np.diag(W[a])*np.diag(W[b])*np.diag(W[c])))
            out.append(np.diag(W[a])@W[b]@np.diag(W[c]))   # sum_ij X_ii Y_ij Z_jj
    return out
ns=len(scalars(np.eye(2),np.eye(2)))
Qs=[cp.Variable((nF,nF),PSD=True) for _ in range(5)]; lam=cp.Variable(ns,nonneg=True)
cons=[]
for t in range(S):
    X=rng.normal(size=(d,d)); Y=rng.normal(size=(d,d)); P=np.diag(rng.normal(size=d)); N=(Y+Y.T)/2
    D=np.trace(P@N@P@P@N@N)-np.trace(P@N@P@N@P@N)
    Fs=Fbasis(P,N); e=0
    for Q,(Wm,M) in zip(Qs,pairs(P,N)):
        G=np.array([[np.trace(Fa.T@Wm@Fb@M) for Fb in Fs] for Fa in Fs]); G=(G+G.T)/2
        e=e+cp.sum(cp.multiply(G,Q))
    e=e+np.array(scalars(P,N))@lam
    cons.append(e==D)
pr=cp.Problem(cp.Minimize(0),cons); pr.solve(solver='CLARABEL')
print("d",d,"samples",S,"scalars",ns,"status",pr.status)
if pr.status=='optimal':
    np.set_printoptions(precision=4,suppress=True)
    for i,Q in enumerate(Qs): print("Q",i,"trace",np.trace(Q.value))
    print("lam nonzero",[(i,round(v,4)) for i,v in enumerate(lam.value) if v>1e-7])
