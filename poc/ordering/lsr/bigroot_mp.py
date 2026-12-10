"""High-precision version of bigroot.py: is tr XY >= trX trY/2 for Christoffel Farey neighbours?"""
import mpmath as mp, random
mp.mp.dps=60; random.seed(7)
fr=0; fd=0; n=0; ex=[]
for t in range(400):
    l=mp.e**random.uniform(0.02,2); p=mp.e**random.uniform(-3,3); r=mp.e**random.uniform(-3,3)
    A=mp.matrix([[l,0],[0,1/l]]); B=mp.matrix([[p,r],[r,(1+r*r)/p]]); tr=lambda M:M[0,0]+M[1,1]
    st=[(B,A,0,(0,1),(1,1))]
    while st:
        X,Y,dep,f1,f2=st.pop(); x,y,z=tr(X),tr(Y),tr(X*Y)
        bad= z<x*y/2
        if dep==0: fr+=bad
        else:
            n+=1; fd+=bad
            if bad and len(ex)<8: ex.append((float(l),float(p),float(r),f1,f2,float((z-x*y/2)/(x*y))))
        if dep<8: C=X*Y; m=(f1[0]+f2[0],f1[1]+f2[1]); st+=[(X,C,dep+1,f1,m),(C,Y,dep+1,m,f2)]
print("root failures",fr,"/400; deep pairs",n,"failures",fd)
for e in ex: print(e)
