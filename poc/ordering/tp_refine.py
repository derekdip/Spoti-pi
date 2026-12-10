import numpy as np, itertools
exec(open('gen_nxn.py').read().split("for d in")[0])
exec(open('tp_adv.py').read().split("def nparams")[0].split("rng=np.random")[1].split("\n",1)[1])
rng=np.random.default_rng(16)
def minors_ok(B,order):
    d=len(B)
    for r in range(2,order+1):
        for I in itertools.combinations(range(d),r):
            for J in itertools.combinations(range(d),r):
                if np.linalg.det(B[np.ix_(I,J)])<=0: return False
    return True
def run(label,gen,N=500):
    tot=fail=0
    for t in range(N):
        A,B=gen()
        if A is None: continue
        for (m,n) in [(4,3),(5,3),(4,4),(6,4),(5,5)]:
            ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n)); T={w:tr(w,A,B) for w in ws}
            tot+=1; fail+= min(T.values())<T[c]*(1-1e-10)
    print(f"{label}: Christoffel not min in {fail}/{tot}",flush=True)
def gen_tp2_not_tp3():
    for _ in range(2000):
        B=np.exp(rng.uniform(-2,2,size=(3,3)))
        if minors_ok(B,2) and np.linalg.det(B)<0: return np.diag(np.exp(rng.uniform(-2,2,3))),B
    return None,None
def gen_tp2_not_tp3_d4():
    for _ in range(4000):
        B=np.exp(rng.uniform(-2,2,size=(4,4)))
        if minors_ok(B,2) and not minors_ok(B,3): return np.diag(np.exp(rng.uniform(-2,2,4))),B
    return None,None
def gen_both_tp(d):
    def g():
        k=(d-1)**2*2+d
        return tp_from(rng.normal(size=k),d,False), tp_from(rng.normal(size=k),d,False)
    return g
def gen_diag_tp(d):
    def g():
        k=(d-1)**2*2+d
        return np.diag(np.exp(rng.uniform(-2,2,d))), tp_from(rng.normal(size=k),d,False)
    return g
run("d=3: A diagonal, B fully TP (control)",gen_diag_tp(3))
run("d=4: A diagonal, B fully TP (control)",gen_diag_tp(4))
run("d=3: A diagonal, B TP2 but det<0",gen_tp2_not_tp3)
run("d=4: A diagonal, B TP2 but not TP3",gen_tp2_not_tp3_d4)
run("d=3: A and B both TP (neither diagonal)",gen_both_tp(3))
run("d=4: A and B both TP (neither diagonal)",gen_both_tp(4))
