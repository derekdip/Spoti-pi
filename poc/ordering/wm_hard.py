import numpy as np
exec(open('gq_paths.py').read().split("def V(w)")[0])
exec(open('wm_gen.py').read().split("def sigma_dom")[0])
hard=["0011001100110101","0010101100110011","00011000110001100101","00110011001100110101","00010100110001100011","00101011001100110011","00111001110011101011","00110101110011100111"]
qq=(0.01,0.05,0.2,0.5,0.8,0.95,1.0)
for s in hard:
    W=tuple(int(c) for c in s); res=[]
    for view in (0,1):
        k=np.array(runs(W,view)); n=len(k); C=np.array(mech(int(k.sum()),n)); P=prep(n)
        bad=sum(1 for r,(Mat,J) in P.items() for q in qq if not cx_leq(Mat@C,Mat@k,q**J))
        res.append((n,bad))
    print(s,"(n,failures of C<=W) per view:",res)
