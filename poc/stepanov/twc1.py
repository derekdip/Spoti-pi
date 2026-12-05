"""TWC-1 (docs/twc-prereg.md): untwisted vs twisted lemniscatic jets; sporadic split-prime divisibility,
inert rates, conductor valuations. Exact arithmetic in Q(sqrt q)."""
import sys, time, json
from fractions import Fraction as Fr
from math import factorial, floor
import sympy as sp, mpmath as mp
from twc_pilot import v, untwisted
NMAX = 302
X, Y = sp.symbols('X Y')
def divpoly(q):
    a = -1; b = 0; E = X**3 + a * X + b
    psi = {0: sp.Integer(0), 1: sp.Integer(1), 2: 2 * Y, 3: 3 * X**4 + 6 * a * X**2 + 12 * b * X - a**2,
           4: 4 * Y * (X**6 + 5 * a * X**4 + 20 * b * X**3 - 5 * a**2 * X**2 - 4 * a * b * X - 8 * b**2 - a**3)}
    red = lambda e: sp.expand(sp.expand(e).subs(Y**2, E)) if False else sp.expand(reduceY(sp.expand(e), E))
    for n in range(5, q + 1):
        m = n // 2
        if n % 2: e = psi[m + 2] * psi[m] ** 3 - psi[m - 1] * psi[m + 1] ** 3
        else: e = sp.cancel(psi[m] / (2 * Y) * (psi[m + 2] * psi[m - 1] ** 2 - psi[m - 2] * psi[m + 1] ** 2))
        psi[n] = red(e)
    return sp.Poly(psi[q], X)
def reduceY(e, E):
    p = sp.Poly(e, Y); out = 0
    for (k,), c in p.terms():
        out += c * E ** (k // 2) * Y ** (k % 2)
    return sp.expand(out)
# Q(sqrt q) arithmetic
def qa(x, y, q): return (x[0] + y[0], x[1] + y[1])
def qm(x, y, q): return (x[0] * y[0] + q * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def to_q(c, q):
    c = sp.expand(sp.radsimp(c)); bq = c.coeff(sp.sqrt(q)); a = sp.nsimplify(sp.expand(c - bq * sp.sqrt(q)))
    return (Fr(int(sp.fraction(a)[0]), int(sp.fraction(a)[1])), Fr(int(sp.fraction(bq)[0]), int(sp.fraction(bq)[1])))
def qinv(x, q):
    n = x[0] ** 2 - q * x[1] ** 2; return (x[0] / n, -x[1] / n)
def power_sums(coeffs, J, q):
    """coeffs: list c_0..c_d (Q(sqrt q) pairs), monic after normalisation; returns s_0..s_J."""
    d = len(coeffs) - 1; lead = qinv(coeffs[-1], q); c = [qm(x, lead, q) for x in coeffs]
    Z = (Fr(0), Fr(0)); s = [(Fr(d), Fr(0))]
    for j in range(1, J + 1):
        acc = Z
        for i in range(1, min(j - 1, d) + 1):          # Newton: sum_{i=1}^{min(j-1,d)} c_{d-i} s_{j-i}
            acc = qa(acc, qm(c[d - i], s[j - i], q), q)
        if j <= d: acc = qa(acc, (j * c[d - j][0], j * c[d - j][1]), q)
        s.append((-acc[0], -acc[1]))
    return s
def Ppolys(N):
    P = {0: [0, 1]}
    for n in range(0, N - 1, 2):
        p = P[n]; d1 = [k * p[k] for k in range(1, len(p))]; d2 = [k * d1[k] for k in range(1, len(d1))]
        out = [0] * (len(p) + 2)
        for k, c in enumerate(d2): out[k + 3] += 4 * c; out[k + 1] -= 4 * c
        for k, c in enumerate(d1): out[k + 2] += 6 * c; out[k] -= 2 * c
        while len(out) > 1 and out[-1] == 0: out.pop()
        P[n + 2] = out
    return P
def twisted(q, P):
    t0 = time.time(); psi = divpoly(q)
    _, facs = sp.factor_list(psi.as_expr(), X, extension=sp.sqrt(q))
    print(f"q={q}: psi_q degree {psi.degree()}, factors over Q(sqrt {q}) of degrees {[sp.Poly(f, X).degree() for f, _ in facs]} ({time.time()-t0:.0f}s)", flush=True)
    mp.mp.dps = 60
    vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    pts = []
    for a in range(q):
        for b in range(q):
            if (a, b) == (0, 0): continue
            chi = 1 if pow((a * a + b * b) % q, (q - 1) // 2, q) == 1 else -1
            pts.append((chi, 1 / sl(mp.mpc(a, b) * vp / q) ** 2))
    groups = []
    for f, e in facs:
        fp = sp.Poly(f, X); fn = sp.lambdify(X, f, 'mpmath')
        signs = {chi for chi, w in pts if abs(fn(w)) < mp.mpf(10) ** -30}
        assert len(signs) == 1 and e == 1, (signs, e)
        groups.append((signs.pop(), [to_q(c, q) for c in reversed(fp.all_coeffs())]))
    J = max(len(p) for p in P.values())
    sums = [(sg, power_sums(cs, J, q)) for sg, cs in groups]
    T = {}
    for n in range(2, NMAX + 1, 4):
        acc = (Fr(0), Fr(0))
        for sg, s in sums:
            for k, c in enumerate(P[n]):
                if c: acc = (acc[0] + sg * 2 * c * s[k][0], acc[1] + sg * 2 * c * s[k][1])
        assert acc[0] == 0, (q, n, acc)     # value is B sqrt(q)
        T[n] = acc[1]
    # numerical check of one value against the definition
    n = 6; num = mp.fsum(chi * mp.diff(lambda z: 1 / sl(z) ** 2, w0, n) for chi, w0 in
                         [(chi, mp.mpc(a, b) * vp / q) for chi, (a, b) in zip([c for c, _ in pts], [(a, b) for a in range(q) for b in range(q) if (a, b) != (0, 0)])]) if q == 3 else None
    if num is not None:
        assert abs(float(T[6]) * 3 ** 0.5 - float(num.real)) < 1e-6 * abs(float(num.real)), "exact/numeric mismatch"
        print(f"  check q=3 n=6: exact {float(T[6]) * 3 ** 0.5:.10g}, numeric {mp.nstr(num, 10)}")
    print(f"  q={q} done ({time.time()-t0:.0f}s)", flush=True)
    return T
if __name__ == "__main__":
    P = Ppolys(NMAX)
    objs = {"U": untwisted(NMAX)}
    for q in (3, 7, 11):
        objs[f"T{q}"] = twisted(q, P)
    ns = list(range(2, NMAX + 1, 4))
    split = [p for p in sp.primerange(5, 1001) if p % 4 == 1]
    inert = [7, 11, 19, 23, 31, 43, 47, 59]
    bad = {k: {(p, n) for p in split for n in ns if v(X[n], p) >= 1} for k, X in objs.items()}
    neg = {k: sorted({p for p in split for n in ns if v(X[n], p) < 0}) for k, X in objs.items()}
    for k in objs: print(f"{k}: {len(bad[k])} bad (p,n) pairs, split p <= 1000; split primes in denominators: {neg[k][:12]}{'...' if len(neg[k]) > 12 else ''}")
    # S1 periodicity
    s1 = {}
    for k, X in objs.items():
        ok = tot = 0
        for p in split:
            if p - 1 > 150: continue
            cls = {}
            for n in ns:
                if v(X[n], p) < 0: continue
                cls.setdefault(n % (p - 1), set()).add(v(X[n], p) >= 1)
            tot += 1; ok += all(len(s) == 1 for s in cls.values())
        s1[k] = (ok, tot)
    print("S1 periodicity (consistent primes / primes):", s1)
    # S2 share of split primes <= 300 bad at some n
    sm = [p for p in split if p <= 300]
    s2 = {k: sum(any((p, n) in bad[k] for n in ns) for p in sm) / len(sm) for k in objs}
    print("S2 share bad:", {k: round(x, 3) for k, x in s2.items()})
    for k in objs: print(f"  {k} bad split primes <= 300:", sorted({p for p, n in bad[k] if p <= 300}))
    # S3
    tw = [k for k in objs if k != "U"]
    s3 = [(p, n) for p, n in bad["U"] if all((p, n) in bad[t] for t in tw)]
    print("S3 (p,n) bad for U and all twists:", s3)
    # S4 shared classes
    def classes(k): return {(p, n % (p - 1)) for p, n in bad[k] if p <= 300}
    s4 = {t: sorted(classes("U") & classes(t)) for t in tw}
    allc = set.intersection(*[classes(k) for k in objs])
    print("S4 classes shared U&T:", {t: len(x) for t, x in s4.items()}, s4, "| all objects:", sorted(allc))
    # S5
    sets = {k: {p for p, n in bad[k] if p <= 300} for k in objs}
    print("S5 sets differ from U:", {t: sets[t] != sets["U"] for t in tw})
    # inert
    inert_res = {}
    for k, X in objs.items():
        for p in inert:
            if k == f"T{p}": continue
            d = [v(X[n], p) - floor(n * p / (p * p - 1)) for n in ns]
            elig = [dd for n, dd in zip(ns, d) if floor(n * p / (p * p - 1)) >= 1]
            inert_res[(k, p)] = (min(d), sum(1 for dd in elig if dd == 0) / max(1, len(elig)),
                                 [n for n, dd in zip(ns, d) if dd < 0][:8])
            print(f"inert {k} p={p}: min(v-g) {min(d)}, equality share {inert_res[(k,p)][1]:.2f}, deficits at n {inert_res[(k,p)][2]}")
    for q in (3, 7, 11):
        vq = [v(objs[f"T{q}"][n], q) for n in ns]
        print(f"C1 q={q}: v_q(T_q,n) for n=2..: {vq[:20]} ...; negative share {sum(x < 0 for x in vq)/len(vq):.2f}")
    verdict = dict(
        S1=all(ok >= 0.95 * tot for ok, tot in s1.values()),
        S2=all(0.10 <= x <= 0.45 for x in s2.values()),
        S3=len(s3) == 0, S4=all(len(x) <= 3 for x in s4.values()) and not allc,
        S5=all(sets[t] != sets["U"] for t in tw),
        I1=all(r[0] >= 0 for (k, p), r in inert_res.items() if k != "U"),
        I2=all(r[1] >= 0.70 for (k, p), r in inert_res.items() if k != "U" and p >= 11),
        I3=all(r[0] >= -1 for (k, p), r in inert_res.items() if k == "U"))
    print("verdict:", verdict)
    json.dump({"verdict": verdict, "s1": s1, "s2": s2, "s3": s3, "s4": {t: x for t, x in s4.items()},
               "inert": {f"{k} {p}": r for (k, p), r in inert_res.items()},
               "bad": {k: sorted(b) for k, b in bad.items()}}, open("twc1.json", "w"), indent=1, default=str)
