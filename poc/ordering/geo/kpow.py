import mpmath as mp, random
mp.mp.dps=50; random.seed(3); maxerr=0
for t in range(40):
    lam=mp.mpf(1+3*random.random()); p=mp.mpf(0.3+3*random.random()); mu_t=mp.mpf(0.01+3.98*random.random())
    r=mp.sqrt(4-mu_t)/(lam-1/lam); q=(1+r*r)/p
    A=mp.matrix([[lam,0],[0,1/lam]]); B=mp.matrix([[p,r],[r,q]])
    K=A**-1*B**-1*A*B; kap=K[0,0]+K[1,1]; x,y,z=lam+1/lam,p+q,(A*B)[0,0]+(A*B)[1,1]; mu=x*x+y*y+z*z-x*y*z
    theta=2*mp.acos(-kap/2); delta=theta/4
    for j in range(-6,7):
        lhs=abs(((K**j)*A*B)[0,0]+((K**j)*A*B)[1,1])/z
        rhs=abs(mp.sin((2*j+1)*delta))/mp.sin(delta)
        maxerr=max(maxerr,abs(lhs-rhs))
print("max |formula error| over 40 pairs, j=-6..6:",mp.nstr(maxerr,5))
# orbifold values: min over j of ratio
for k in range(2,8):
    d=mp.pi/(2*k); print(k,"theta=2pi/%d mu=%s"%(k,mp.nstr(2-2*mp.cos(mp.pi/k),6)),"min_j ratio=",mp.nstr(min(abs(mp.sin((2*j+1)*d))/mp.sin(d) for j in range(-50,50)),6))
