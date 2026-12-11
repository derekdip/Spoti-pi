"""A-basis tensor route.  F(a,b,c) = sum_ijk alpha_i alpha_j alpha_k (B^a)_ij (B^b)_jk (B^c)_ki.
For a step/comparison F(l) >= F(l'), let X = Sym_ijk[ B^l1 x B^l2 x B^l3 ] - Sym[ B^l1' x B^l2' x B^l3' ] (triangle tensors).
If X >= 0 entrywise for every DNN B, the inequality holds for EVERY positive diagonal A (a proof).
Test entrywise sign over DNN B (and over entrywise-nonneg indefinite B for contrast)."""
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def dnn(d,sc):
    while True:
        B=randpd(d,sc); s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return B/np.linalg.eigvalsh(B).max()
def tri(B,l):
    P=[np.linalg.matrix_power(B,k) for k in l]
    T=np.einsum('ij,jk,ki->ijk',*P)
    return sum(np.transpose(T,perm) for perm in itertools.permutations(range(3)))/6
tests=[((1,2,3),(2,2,2)),((2,1,3),(2,2,2)),((1,0,4),(1,1,3)),((1,1,3),(1,2,2)),((0,2,4),(2,2,2)),
       ((2,1,4),(2,2,3)),((1,2,4),(2,2,3)),((1,3,4),(2,3,3)),((2,0,4),(2,1,3)),((1,0,5),(1,1,4)),((3,1,5),(3,2,4))]
for big,small in tests:
    neg=0; N=3000; worst=0
    for _ in range(N):
        B=dnn(rng.integers(2,6),rng.uniform(.5,4)); X=tri(B,big)-tri(B,small)
        m=X.min()/np.abs(X).max(); worst=min(worst,m)
        if m< -1e-12: neg+=1
    print(f"F{big} - F{small}: tensor has negative entry in {neg}/{N}  (worst rel {worst:.2e})",flush=True)
