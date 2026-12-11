import numpy as np
rng=np.random.default_rng(7); st={}
for t in range(400000):
    Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,3)
    for _ in range(rng.integers(0,4)): Y[rng.integers(3),rng.integers(3)]=0
    k=np.array([Y[2,1]-Y[1,2],Y[0,2]-Y[2,0],Y[1,0]-Y[0,1]])
    cyc= (k>0).all() or (k<0).all()
    ev=np.linalg.eigvals(Y); real=np.abs(ev.imag).max()<1e-10 and ev.real.min()>=0
    gap=np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y)
    key=(cyc,real); a=st.setdefault(key,[0,0]); a[0]+=1; a[1]+=gap<-1e-12
for k,v in sorted(st.items()): print("cyclic k=%s nonneg-real-spec=%s: n=%d gap<0: %d"%(k[0],k[1],v[0],v[1]))
