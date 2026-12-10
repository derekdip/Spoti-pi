"""Independent reviewer check of Lemma gain at 400 digits (min diamond gain over long words P and rank-one limits, fixed short Q)."""
import mpmath as mp, random, itertools
mp.mp.dps=400
random.seed(2)
def mm(X,Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0],X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],[X[1][0]*Y[0][0]+X[1][1]*Y[1][0],X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def tr(X): return X[0][0]+X[1][1]
I=[[mp.mpf(1),mp.mpf(0)],[mp.mpf(0),mp.mpf(1)]]
def word(w,A,B):
    M=I
    for ch in w: M=mm(M,A if ch=='A' else B)
    return M
def G(P,Q,AB,BA):
    t=lambda X,Y: tr(mm(mm(mm(P,X),Q),Y))
    return mp.log(t(AB,BA))+mp.log(t(BA,AB))-mp.log(t(BA,BA))-mp.log(t(AB,AB))
cases=[(1.01,5.0,0.05),(30,0.02,40),(1.2,0.01,0.3),(1.05,50,0.02)]+[(1+random.expovariate(0.7),random.expovariate(0.7),random.expovariate(0.7)) for _ in range(5)]
for (l,p,r) in cases:
    l,p,r=mp.mpf(l),mp.mpf(p),mp.mpf(r); q=(1+r*r)/p
    A=[[l,0],[0,1/l]]; B=[[p,r],[r,q]]; AB=mm(A,B); BA=mm(B,A)
    mu=tr(A)**2+tr(B)**2+tr(AB)**2-tr(A)*tr(B)*tr(AB)
    out=[]
    for Qw in ['','A','B','AB','BA','AAA','BBB','ABAB']:
        Q=word(Qw,A,B); gm=mp.inf; arg=None
        for _ in range(150):
            L=random.randint(0,250); pa=random.random()
            w=''.join('A' if random.random()<pa else 'B' for _ in range(L))
            g=G(word(w,A,B),Q,AB,BA)
            if g<gm: gm,arg=g,w[:10]+'..%d'%len(w)
        for k in range(0,250,10):
            for w in ['A'*k,'B'*k,'A'*k+'B','B'*k+'A','A'*k+'B'*k]:
                g=G(word(w,A,B),Q,AB,BA)
                if g<gm: gm,arg=g,w[:10]+'..%d'%len(w)
        # rank one: exact formula vs grid
        rk=mp.inf
        for a in mp.linspace(0,mp.pi/2,25):
            for b in mp.linspace(0,mp.pi/2,25):
                u=[mp.cos(a),mp.sin(a)]; v=[mp.cos(b),mp.sin(b)]
                P=[[u[0]*v[0],u[0]*v[1]],[u[1]*v[0],u[1]*v[1]]]
                rk=min(rk,G(P,Q,AB,BA))
        out.append((Qw,float(gm),arg,float(rk)))
    print('mu=%.5g'%float(mu))
    for o in out: print('   Q=%-5s minG_words=%.3e (%s) minG_rank1=%.3e'%o)
