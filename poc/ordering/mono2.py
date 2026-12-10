import numpy as np
exec(open('mono_tau.py').read().split("taus=")[0])
taus=np.linspace(0.01,0.999,80)
tests={
 "D/tau^2":            lambda Zk,ZC,Z0,t: (Zk-ZC)/t**2,
 "D/tau^2 nonincr":    lambda Zk,ZC,Z0,t: -(Zk-ZC)/t**2,
 "D/(ZC-Z0)":          lambda Zk,ZC,Z0,t: (Zk-ZC)/(ZC-Z0),
 "D/(ZC-Z0) nonincr":  lambda Zk,ZC,Z0,t: -(Zk-ZC)/(ZC-Z0),
 "log(Zk-Z0)/(ZC-Z0)": lambda Zk,ZC,Z0,t: np.log((Zk-Z0)/(ZC-Z0)),
 "D*(1-t^2)^(-n/2)":   None,
}
res={k:[0,0] for k in tests}
for n in range(3,8):
    for m in range(1,10):
        if n+m>13: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.05,0.5,2.0):
                for c in (0.0,0.4,-0.7,2.0):
                    Zk=np.array([Zd(k,a,c,t) for t in taus]); ZC=np.array([Zd(C,a,c,t) for t in taus]); Z0=Zd(C,a,c,0.0)
                    for name,f in tests.items():
                        if f is None: v=(Zk-ZC)*(1-taus**2)**(-n/2)
                        else: v=f(Zk,ZC,Z0,taus)
                        res[name][0]+=1; res[name][1]+= np.any(np.diff(v)< -1e-9*np.abs(v[:-1]).max())
for k,(t,b) in res.items(): print(f"{k:22s} non-monotone {b}/{t}")
