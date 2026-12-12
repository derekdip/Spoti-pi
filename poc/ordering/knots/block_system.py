"""Exact block-parameter form of the complete structure (punctured-torus bundle b++W, SnapPy shapes).
In each block (hinge h1 to hinge h2) use v = z' for R-blocks and v = 1/z' for L-blocks. Then
   interior:   v_{j-1} v_{j+1} = (v_j - 1)^2                       (h1 < j < h2)
   long edge:  v_{h1-1} v_{h2+1} = prod_{j=h1..h2} (v_j/(v_j-1))^2
These are all N edge equations. Prints max residuals over random words (observed ~1e-13).
"""
import snappy, warnings, random; warnings.filterwarnings('ignore')
random.seed(5)
def check(W):
    M=snappy.ManifoldHP('b++'+W); z=[complex(x) for x in M.tetrahedra_shapes('rect')]; N=len(W)
    a=[1/(1-x) for x in z]
    H=[i for i in range(N) if W[i-1]!=W[i]]
    worst_int=worst_long=0
    for t,h1 in enumerate(H):
        h2=H[(t+1)%len(H)]; k=(h2-h1)%N
        letter=W[h1]
        idx=[(h1+m)%N for m in range(-1,k+2)]       # h1-1 .. h2+1
        v=[(a[i] if letter=='R' else 1/a[i]) for i in idx]
        for m in range(2,k+1):                        # interior indices h1+1..h2-1 -> positions 2..k
            worst_int=max(worst_int,abs(v[m-1]*v[m+1]-(v[m]-1)**2))
        prod=1
        for m in range(1,k+2): prod*=(v[m]/(v[m]-1))**2
        worst_long=max(worst_long,abs(v[0]*v[k+2]/prod-1))
    return worst_int,worst_long
ws=['LR','LLR','LRLRR','LLLRRRRLRRLLRRRRRR','LRRRLRRRRLRRRRLRRRLRRRRLRRRRLRRRR']+[''.join(random.choice('LR') for _ in range(random.randint(5,40))) for _ in range(30)]
mx=[0,0]
for W in ws:
    if len(set(W))<2: continue
    i,l=check(W); mx=[max(mx[0],i),max(mx[1],l)]
print('max interior residual %.2e   max long-edge residual %.2e  over %d words'%(mx[0],mx[1],len(ws)))
