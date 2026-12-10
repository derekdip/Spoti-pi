import sympy as sp
exec(open('star_cop.py').read().split('# try to divide')[0])
fl=sp.factor_list(sp.expand(num))
for f,e in fl[1]: print(e, sp.Poly(f).total_degree(), str(f)[:150])
