# Hadamard-power path: P(s) = D R^{os} D, s in [1,inf), PSD for d=3 (FitzGerald-Horn), -> diagonal (class a, proven).
# Is D(P(s),N) monotone in s?  Also try other normalizations (gap / tr((PN)^3)).
import numpy as np
rng=np.random.default_rng(31)
def gap(P,N): return np.trace(P@N@P@P@N@N)-np.trace(P@N@P@N@P@N)
ss=np.concatenate([np.linspace(1,3,41),np.linspace(3.2,40,60)])
nonmono=0; nonmono_rel=0; N_=20000
for t in range(N_):
    X=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,4); Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,4)
    P=X@X.T; N=Y@Y.T
    dg=np.sqrt(np.diag(P)); R=P/np.outer(dg,dg)
    vals=[];rels=[]
    for s in ss:
        Ps=np.outer(dg,dg)*R**s
        g=gap(Ps,N); vals.append(g); rels.append(g/np.trace(Ps@N@Ps@N@Ps@N))
    vals=np.array(vals); rels=np.array(rels)
    sc=np.abs(vals).max()+1e-300
    if np.any(np.diff(vals)>1e-10*sc): nonmono+=1
    if np.any(np.diff(rels)>1e-10): nonmono_rel+=1
print("gap increasing somewhere along path:",nonmono/N_,"  relative gap increasing:",nonmono_rel/N_)
