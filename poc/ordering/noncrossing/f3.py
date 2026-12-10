import sympy as sp
exec(open('star_cop.py').read().split('# try to divide')[0])
g=k*l*t-(k**2-1)*(l**2-1)
N=sp.expand(num)
print("value on mu=4 surface (t=(k^2-1)(l^2-1)/(kl)):", sp.simplify(N.subs(t,(k**2-1)*(l**2-1)/(k*l)))==0)
quo,rem=sp.div(N,sp.expand(g),t); print("rem==0:",sp.expand(rem)==0)
