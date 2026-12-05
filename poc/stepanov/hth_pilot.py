"""Pilot (declared): is G(z,w) = exp(-k zw) Theta(z,w)/T0, Theta = sum_{lam in Z[i]} exp(-pi|lam|^2 + lam z + conj(lam) w),
'pure' (every coefficient of z^a w^b a rational times s^(a+b), s = varpi/pi) for some k? Try k = 1/(2 pi) (found by hand from (1,1),(2,2))."""
import mpmath as mp, math
mp.mp.dps = 400; R = 20
pts = [mp.mpc(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
wts = [mp.exp(-mp.pi * abs(z) ** 2) for z in pts]; T0 = mp.fsum(wts)
s = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)) / mp.pi
Tc = {}
def T(a, b):
    if (a, b) not in Tc: Tc[(a, b)] = mp.fsum(wi * z ** a * mp.conj(z) ** b for wi, z in zip(wts, pts)).real / T0
    return Tc[(a, b)]
k = 1 / (2 * mp.pi)
def Gcoef(a, b):
    return mp.fsum((-k) ** j / mp.factorial(j) * T(a - j, b - j) / (mp.factorial(a - j) * mp.factorial(b - j)) for j in range(min(a, b) + 1))
worst = 0
for a in range(0, 21):
    for b in range(0, 21 - a):
        if (a - b) % 4: continue
        r = Gcoef(a, b) / s ** (a + b)
        D = mp.factorial(a) * mp.factorial(b) * mp.mpf(4) ** (a + b)
        x = r * D; n = mp.nint(x); err = abs(x - n)
        worst = max(worst, float(err))
        if a + b <= 8 or err > 1e-100: print(a, b, "a!b!4^(a+b) * g/s^(a+b) =", int(n), " err", mp.nstr(err, 3))
print("worst distance from an integer over a+b <= 20:", worst)
