"""Sporadic classes of the twisted jets T_q mod p, all split p < PMAX (q = 3, 7, 11)."""
import sys, json, contextlib, io, time
import sympy as sp, mpmath as mp
with contextlib.redirect_stdout(io.StringIO()):
    import twc1
PMAX = int(sys.argv[1])
def factors(q):
    psi = twc1.divpoly(q)
    _, facs = sp.factor_list(psi.as_expr(), twc1.X, extension=sp.sqrt(q))
    mp.mp.dps = 60
    vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    pts = [(1 if pow((a * a + b * b) % q, (q - 1) // 2, q) == 1 else -1, 1 / sl(mp.mpc(a, b) * vp / q) ** 2)
           for a in range(q) for b in range(q) if (a, b) != (0, 0)]
    out = []
    for f, e in facs:
        fn = sp.lambdify(twc1.X, f, 'mpmath'); sg = {chi for chi, w in pts if abs(fn(w)) < mp.mpf(10) ** -30}
        assert len(sg) == 1
        out.append((sg.pop(), [twc1.to_q(c, q) for c in reversed(sp.Poly(f, twc1.X).all_coeffs())]))
    return out
def run(q, F, p):
    md = lambda x: x.numerator * pow(x.denominator, -1, p) % p
    mul = lambda a, b: ((a[0] * b[0] + q * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    def inv(a):
        n = (a[0] * a[0] - q * a[1] * a[1]) % p; ni = pow(n, -1, p); return (a[0] * ni % p, -a[1] * ni % p)
    J = (p - 3) // 2 + 2
    S = [(0, 0)] * (J + 1)
    for sg, cs in F:
        c = [(md(a), md(b)) for a, b in cs]; d = len(c) - 1; li = inv(c[-1]); c = [mul(x, li) for x in c]
        s = [(d % p, 0)]
        for j in range(1, J + 1):
            acc = [0, 0]
            for i in range(1, min(j - 1, d) + 1):
                t = mul(c[d - i], s[j - i]); acc[0] += t[0]; acc[1] += t[1]
            if j <= d: acc[0] += j * c[d - j][0]; acc[1] += j * c[d - j][1]
            s.append((-acc[0] % p, -acc[1] % p))
        S = [((S[j][0] + sg * s[j][0]) % p, (S[j][1] + sg * s[j][1]) % p) for j in range(J + 1)]
    bad = []; P = [0, 1]
    for n in range(0, p - 2, 2):
        if n >= 2 and n % 4 == 2:
            v = [sum(P[k] * S[k][t] for k in range(len(P))) % p for t in (0, 1)]
            assert v[0] == 0
            if v[1] == 0: bad.append(n + 2)
        d1 = [k * P[k] % p for k in range(1, len(P))]; d2 = [k * d1[k] % p for k in range(1, len(d1))]
        out = [0] * (len(P) + 2)
        for k, x in enumerate(d2): out[k + 3] += 4 * x; out[k + 1] -= 4 * x
        for k, x in enumerate(d1): out[k + 2] += 6 * x; out[k] -= 2 * x
        P = [x % p for x in out]
        while len(P) > 1 and P[-1] == 0: P.pop()
    return bad
if __name__ == "__main__":
    res = {}
    for q in (3, 7, 11):
        F = factors(q); t0 = time.time(); res[f"T{q}"] = {}
        for p in sp.primerange(13, PMAX):
            p = int(p)
            if p % 4 == 1 and p != q: res[f"T{q}"][p] = run(q, F, p)
        print(q, "done", round(time.time() - t0), flush=True)
    json.dump(res, open(f"twc5_twbad_{PMAX}.json", "w"))
