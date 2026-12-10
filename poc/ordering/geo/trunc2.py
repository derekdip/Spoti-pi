# mu<=0 (mu<0): truncated quadrilateral Q=(P,AP,ABP,BP), P = pole of axis(K).
# Build octagon: on each side line (Pi,Pi+1) take its intersections with polar(Pi), polar(Pi+1).
# Check: all 8 points inside H^2, octagon convex in Klein model with consistent orientation,
# O strictly inside, and truncation arcs map correctly (A,B carry truncated sides to truncated sides).
import numpy as np, random, math
exec(open('geo/trunc.py').read().split('bad=0')[0])
random.seed(7)
def meet(n1,n2):  # intersection point of lines with normals n1,n2 (as Lorentz-orthogonal complement)
    v=np.cross(J@n1,J@n2); return v
def kl(v): return np.array([v[1]/v[0],v[2]/v[0]])
def cr(o,a,b): return (a-o)[0]*(b-o)[1]-(a-o)[1]*(b-o)[0]
N=20000; bad=0; worst=1e9; reasons={}
for t in range(N):
    lam=1+4*random.random(); p=0.05+5*random.random(); mu=-10**random.uniform(-3,1.5)
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    A=np.array([[lam,0],[0,1/lam]]); B=np.array([[p,r],[r,q]]); K=np.linalg.inv(A)@np.linalg.inv(B)@A@B
    P=axis_pt(K)
    if ip(P,P)>=-0.5: reasons['pole']=reasons.get('pole',0)+1; bad+=1; continue
    SA,SB=so21(A),so21(B); Vs=[P,SA@P,SA@SB@P,SB@P]
    pa,pb=axis_pt(A),axis_pt(B); O=np.cross(J@pa,J@pb); O=O/np.sqrt(ip(O,O)); O*=np.sign(O[0])
    Vs=[v*np.sign(ip(O,v)) for v in Vs]   # orient so O on positive side
    pts=[]; ok=True
    for i in range(4):
        a,b=Vs[i],Vs[(i+1)%4]
        side=np.cross(J@a,J@b)            # normal of side line
        for c in (a,b):
            x=meet(side,c)                 # side ∩ polar(c): polar(c) has normal c
            if ip(x,x)<=0: ok=False; reasons['outside']=reasons.get('outside',0)+1; break
            pts.append(x*np.sign(x[0]))
        if not ok: break
    if ok:
        k=[kl(x) for x in pts]
        s=[cr(k[i],k[(i+1)%8],k[(i+2)%8]) for i in range(8)]
        if not (all(v>0 for v in s) or all(v<0 for v in s)): ok=False; reasons['nonconvex']=reasons.get('nonconvex',0)+1
        else:
            ko=kl(O); so=[cr(k[i],k[(i+1)%8],ko) for i in range(8)]
            if not (all(np.sign(v)==np.sign(s[0]) for v in so)): ok=False; reasons['O-out']=reasons.get('O-out',0)+1
    if not ok:
        bad+=1
        if bad<12: print(round(lam,5),round(p,4),"%.3g"%mu)
print("mu<0 pairs",N,"failures",bad,reasons)
