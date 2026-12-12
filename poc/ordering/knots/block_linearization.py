"""Block linearization of the complete structure on punctured-torus bundles (checked against SnapPy).

Inside a block (run of equal letters), each non-hinge index j is a 4-valent edge.
R-blocks: corners z'_{j-1}, z''_j, z''_j, z'_{j+1}, so z'_{j-1} (z''_j)^2 z'_{j+1} = 1; put a_j = z'_j = 1/(1-z_j).
L-blocks: corners z'_{j-1}, z_j, z_j, z'_{j+1};                                    put a_j = 1 - z_j.
(SnapPy's shape conventions for the 'b++' layered triangulation.) In both cases this gives the recurrence
        a_{j+1} a_{j-1} = (a_j - 1)^2.
Putting a_j = y_j^2 (sign chosen so that y_{j+1}y_{j-1} = y_j^2 - 1, the Cassini identity) gives
        y_{j+1} + y_{j-1} = t_B * y_j,   t_B = 2 cos(theta_B)  constant on the block,
i.e. y_j = sin(j theta_B + phi_B)/sin(theta_B): each block is a power of [[t_B,-1],[1,0]].
Also z_j = y_{j+1} y_{j-1} / y_j^2, so products of z_j over a block telescope.
Usage (needs SnapPy): python3 -I block_linearization.py
"""
import snappy, warnings, cmath; warnings.filterwarnings('ignore')
for W in ['L'+'R'*16,'LRRRRRLRR','LLLRRRRLRRLLRRRRRR','LRRRLRRRRLRRRRLRRRLRRRRLRRRRLRRRR']:
    M=snappy.ManifoldHP('b++'+W); z=[complex(x) for x in M.tetrahedra_shapes('rect')]; N=len(z)
    blocks=[]; worst_t=0
    for j in range(N):
      if W[j-1]!=W[j]: continue           # hinge index
      a=[(1/(1-x) if W[j]=='R' else 1-x) for x in z]; y=[cmath.sqrt(x) for x in a]; cur=None
      if True:
        if abs(a[(j+1)%N]*a[j-1]-(a[j]-1)**2)<1e-9:
            yp,ym,y0=y[(j+1)%N],y[j-1],y[j]
            if abs(yp*ym-(y0*y0-1))>1e-8: yp=-yp
            t=(yp+ym)/y0
            if blocks and blocks[-1][0]==j-1 and W[j-1]==W[j-2] and abs(t-blocks[-1][1])>1e-9: worst_t=max(worst_t,abs(t-blocks[-1][1]))
            blocks.append((j,t))
    print(W, 'non-hinge indices satisfying the recurrence:',len(blocks),'of',sum(W[j-1]==W[j] for j in range(N)),
          '| distinct block traces:',sorted(set((round(t.real,6),round(t.imag,6)) for _,t in blocks)), '| t jump inside a run:',worst_t)
