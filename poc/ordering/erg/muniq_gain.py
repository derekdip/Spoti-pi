"""Illustration of the measure-uniqueness argument (Thm muniq): for a generic segment W_N of a
non-Sturmian ergodic measure, the crossing translate h' = h(.+k)-c gives a submodularity gain
G_N = 2F(h) - F(h^h') - F(hvh') that grows LINEARLY in N (rate ~ g0 * density of the defect
pattern), so the excess per letter of W_N over the Sturmian bound stays bounded below."""
import numpy as np
rng=np.random.default_rng(5)
def logtr(word,A,B):
    M=np.eye(2); s=0.0
    for c in word:
        M=M@(A if c else B); n=np.abs(M).max(); M/=n; s+=np.log(n)
    return s+np.log(np.trace(M))
def heights(word):  # h(i) = #A in word[0:i], i=0..N
    return np.concatenate([[0],np.cumsum(word)])
def word_of(h): return (np.diff(h)).astype(int)
def translate(word,k):
    N=len(word); w2=np.concatenate([word,word])
    win=np.array([w2[i:i+k].sum() for i in range(N)])
    return win
for (l,p,r) in [(1.8,1.2,0.7),(1.3,0.5,2.0),(3.0,2.0,0.2)]:
    A=np.diag([l,1/l]); B=np.array([[p,r],[r,(1+r*r)/p]])
    for N in [200,400,800,1600]:
        w=(rng.random(N)<0.4).astype(int)   # Bernoulli(0.4) segment, cyclic
        m=w.sum(); k=5
        win=translate(w,k); c=int(round(np.median(win)))
        # h'-h at position i (mod N) = win[i]-c ; build h, h' as periodic height functions
        h=heights(w)[:-1]; w2=np.concatenate([w,w]); hp=np.array([h[i]+win[i]-c for i in range(N)])
        lo=np.minimum(h,hp); hi=np.maximum(h,hp)
        # convert back to cyclic words: step at i is value(i+1)-value(i), with wrap value(N)=value(0)+m
        def steps(g): return np.diff(np.concatenate([g,[g[0]+m]]))
        sl,sh=steps(lo),steps(hi)
        assert set(np.unique(sl))<= {0,1} and set(np.unique(sh))<= {0,1} and sl.sum()==m==sh.sum()
        G=2*logtr(w,A,B)-logtr(sl,A,B)-logtr(sh,A,B)
        print(f"lam={l} p={p} r={r} N={N}: gain G_N={G:.4f}  G_N/N={G/N:.5f}")
