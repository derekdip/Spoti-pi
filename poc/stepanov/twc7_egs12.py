"""Order-12 elliptic Gauss sums S(F, j) = sum_n chi_j(n) F(n u0), u0 = (1-i) varpi / lambda, chi_j of order dividing 12."""
import sys, json
import mpmath as mp, sympy as sp
def primary(p):
    R = int(p ** .5) + 2
    return next((a, b) for a in range(-R, R) for b in range(-R, R) if a * a + b * b == p and (a - 1 + b) % 4 == 0 and (b - a + 1) % 4 == 0)
def sums(p, dps=30):
    mp.mp.dps = dps
    a, b = primary(p); lam = mp.mpc(a, b)
    w = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    g = int(sp.primitive_root(p)); m = (p - 1) // 12
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    u0 = (1 - 1j) * w / lam
    vals = {n: (sl(n * u0), sl(n * u0 + w / 2)) for n in range(1, p)}
    out = {}
    for j in range(12):
        z = mp.exp(2j * mp.pi * j / 12)
        S = [mp.mpc(0)] * 3
        for n in range(1, p):
            c = z ** (ind[n] // m % 12) if False else mp.exp(2j * mp.pi * j * ind[n] / 12 / m)
            s, cc = vals[n]
            S[0] += c * s; S[1] += c / s; S[2] += c * cc
        out[j] = [float(abs(v)) for v in S]
    return out
if __name__ == "__main__":
    import twc7_onishi
    for p in [int(x) for x in sys.argv[1].split(",")]:
        o = sums(p)
        zeros = [(j, ["sl", "1/sl", "cl"][t]) for j, v in o.items() for t in range(3) if v[t] < 1e-15]
        print(p, p % 16, "exact zeros (j, F):", zeros, "| typical sizes", [round(min(v), 2) for v in list(o.values())[:4]], flush=True)
