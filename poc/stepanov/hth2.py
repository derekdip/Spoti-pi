"""HTH-2 (docs/hth2-prereg.md): beta-free slice test for rank-2 Hermitian thetas over Z[i] at l = 3."""
import mpmath as mp, json, time
mp.mp.dps = 120
R = 11
LATS = {"L1": (None, None), "L2": (1, mp.mpc(1, 1)), "L3": (1, mp.mpc(2, 0)), "L4": (mp.mpc(0, 1), mp.mpc(2, 1)),
        "L5": (2, mp.mpc(2, 1))}
def in_lat(x, y, u, p):
    if p is None: return True
    q = (x - u * y) / p
    return abs(q.real - round(float(q.real))) < 1e-9 and abs(q.imag - round(float(q.imag))) < 1e-9
pts = [complex(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if a * a + b * b <= R * R]
W = {z: mp.exp(-mp.pi * (z.real ** 2 + z.imag ** 2)) for z in pts}
varpi = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)); s2 = varpi / mp.pi / 2
KS = (4, 8, 12, 16)

def ident(x):
    """Return (poly, 3-integral?) for a real algebraic number, or (None, None)."""
    if abs(x) < mp.mpf(10) ** -100: return ([1, 0], True)
    for deg in range(1, 9):
        c = mp.findpoly(x, deg, maxcoeff=10 ** 14)
        if c:
            lead = c[0]; ok = True
            for a in c[1:]:
                fr = mp.mpf(a) / lead
                from fractions import Fraction
                F = Fraction(int(a), int(lead))
                if F.denominator % 3 == 0: ok = False
            return (c, ok)
    return (None, None)

out = {}
for name, (u, p) in LATS.items():
    t = time.time()
    lam = [(mp.mpc(x), mp.mpc(y)) for x in pts for y in pts if in_lat(complex(x), complex(y), u, p)]
    if p is None:
        funcs = {"x": lambda X, Y: X, "y": lambda X, Y: Y, "x+y": lambda X, Y: X + Y, "x+iy": lambda X, Y: X + 1j * Y}
    else:
        funcs = {"l1": lambda X, Y: Y, "l2": lambda X, Y, u=u, p=p: (X - u * Y) / p,
                 "l1+l2": lambda X, Y, u=u, p=p: Y + (X - u * Y) / p, "l1+il2": lambda X, Y, u=u, p=p: Y + 1j * (X - u * Y) / p}
    wts = [W[complex(X)] * W[complex(Y)] for X, Y in lam]; T0 = mp.fsum(wts)
    res = {}
    for fn, f in funcs.items():
        vals = [f(X, Y) for X, Y in lam]
        c = {}
        for k in KS:
            m = mp.fsum(w * v ** k for w, v in zip(wts, vals))
            c[k] = m / (mp.factorial(k) * T0) / s2 ** k
        combos = {"c4": c[4], "c8": c[8], "c12+": c[12] + c[4] * 4 / 3, "c12-": c[12] - c[4] * 4 / 3,
                  "c16+": c[16] + c[8] * 8 / 3, "c16-": c[16] - c[8] * 8 / 3}
        r = {}
        for cn, val in combos.items():
            pr, okr = ident(mp.re(val)); pi_, oki = ident(mp.im(val))
            ok = None if (okr is None or oki is None) else (okr and oki)
            r[cn] = dict(re=mp.nstr(mp.re(val), 15), im=mp.nstr(mp.im(val), 15), re_poly=pr, im_poly=pi_, integral=ok)
        res[fn] = r
        print(f"{name} {fn}: " + "; ".join(f"{cn} {'ok' if v['integral'] else ('FAIL' if v['integral'] is False else '??')}"
                                          f" ({v['re']}{'' if v['im'] in ('0.0', '0') else ' + i ' + v['im']})"
                                          for cn, v in r.items() if cn in ("c4", "c8")) +
              " | deg12/16: " + " ".join(f"{cn}:{'ok' if v['integral'] else ('F' if v['integral'] is False else '?')}"
                                         for cn, v in r.items() if cn not in ("c4", "c8")), flush=True)
    out[name] = res
    print(f"  ({len(lam)} lattice points, {time.time() - t:.0f}s)", flush=True)
json.dump(out, open(__file__.replace("hth2.py", "hth2.json"), "w"), indent=1, default=str)
