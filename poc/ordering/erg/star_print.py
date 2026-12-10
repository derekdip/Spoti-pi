"""Print the certificate polynomial Pi of Prop. star in a human-readable grouped form."""
exec(open(__file__.replace('star_print.py','star_sym2.py')).read().split('# check each')[0])
num3=sp.cancel(num2/p**2) if sp.rem(sp.Poly(num2,p),sp.Poly(p**2,p)).is_zero else num2
P_=sp.Poly(sp.expand(num3), dP,dQ)
for mon,coef in P_.terms():
    print(mon, sp.factor(coef))
