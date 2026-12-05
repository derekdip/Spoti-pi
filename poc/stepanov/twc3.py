"""TWC-3 (docs/twc3-prereg.md): V1 Hasse identity D^p = c_p D mod p; V2 first-layer explicit reciprocity
for elliptic units of Q(i)(E[p]) vs the TWC-1 jets, with exact constants."""
import sys, time, json, contextlib, io
from fractions import Fraction as Fr
from math import factorial
import sympy as sp, mpmath as mp, cypari2
with contextlib.redirect_stdout(io.StringIO()):          # twc_pilot prints on import
    from twc_pilot import untwisted
from twc1 import divpoly, to_q, power_sums, Ppolys, X
pari = cypari2.Pari(); pari.allocatemem(8 * 10**9, silent=True)

# ---------------- V1 ----------------
def polmul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] = (out[i + j] + x * y) % p
    return out
def deriv(a, p): return [(i * a[i]) % p for i in range(1, len(a))] or [0]
def add(a, b, p):
    n = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
def trim(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def V1(p):
    f = [0, p - 1, 0, 1]; fp = [p - 1, 0, 3]
    Q = [2]                                   # D X = Y * 2
    for r in range(1, (p - 1) // 2 + 1):
        R = trim(polmul([2], deriv(Q, p), p))            # D(Y Q) = f' Q + 2 f Q'  = R(X);  D R = 2 Y R'
        R = trim(add(polmul(fp, Q, p), polmul([2], polmul(f, deriv(Q, p), p), p), p))
        Q = trim(polmul([2], deriv(R, p), p))
    c = 0; fe = [1]
    for _ in range((p - 1) // 2): fe = polmul(fe, f, p)
    c = fe[p - 1] if len(fe) > p - 1 else 0
    return Q, c

# ---------------- V2 ----------------
def twist_data(q, J, NJ):
    """power-sum differences b_m (sqrt q coefficient of s_m(A) - s_m(B)), m<=J, and jets B_n, n<=NJ."""
    psi = divpoly(q)
    _, facs = sp.factor_list(psi.as_expr(), X, extension=sp.sqrt(q))
    mp.mp.dps = 60
    vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    pts = [(1 if pow((a * a + b * b) % q, (q - 1) // 2, q) == 1 else -1, 1 / sl(mp.mpc(a, b) * vp / q) ** 2)
           for a in range(q) for b in range(q) if (a, b) != (0, 0)]
    P = Ppolys(NJ); JJ = max(J, max(len(x) for x in P.values()))
    sums = []
    for f, e in facs:
        fn = sp.lambdify(X, f, 'mpmath'); signs = {chi for chi, w in pts if abs(fn(w)) < mp.mpf(10) ** -30}
        assert len(signs) == 1 and e == 1
        sums.append((signs.pop(), power_sums([to_q(c, q) for c in reversed(sp.Poly(f, X).all_coeffs())], JJ, q)))
    b = [None] + [sum(sg * s[m][1] for sg, s in sums) for m in range(1, J + 1)]
    for m in range(1, J + 1): assert sum(sg * s[m][0] for sg, s in sums) == 0
    B = {}
    for n in range(2, NJ + 1, 2):
        acc = [Fr(0), Fr(0)]
        for sg, s in sums:
            for k, c in enumerate(P[n]):
                if c: acc[0] += sg * 2 * c * s[k][0]; acc[1] += sg * 2 * c * s[k][1]
        assert acc[0] == 0; B[n] = acc[1]
    return b, B
def full_sums(q, J):
    psi = divpoly(q); cs = [(Fr(int(c)), Fr(0)) for c in reversed(psi.all_coeffs())]
    return [s[0] for s in power_sums(cs, J, q)]

def kernel_poly(p):
    """Kernel polynomial of p0 = idealprimedec(Q(i),p)[1] = (pi): prod_{c=1}^{(p-1)/2} (X - wp(c varpi/pi))."""
    K = pari('nfinit(y^2+1)'); pr = pari.idealprimedec(K, p)[0]
    pi = None
    for a in range(1, p):
        for b in range(1, p):
            if a * a + b * b == p and int(pari.nfeltval(K, pari(f"{a}+{b}*y"), pr)) == 1: pi = (a, b)
    a, b = pi; e = (p - 1) // 2
    mp.mp.dps = 40 + 4 * p
    vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    w = vp / mp.mpc(a, b)
    xs = [1 / sl(c * w) ** 2 for c in range(1, e + 1)]
    co = [mp.mpc(1)]
    for x in xs:                                         # multiply by (X - x); co[j] = coeff of X^j
        co = [(co[j - 1] if j > 0 else 0) - x * (co[j] if j < len(co) else 0) for j in range(len(co) + 1)]
    gauss, err = [], 0
    for c in co:
        re, im = mp.nint(c.real * p), mp.nint(c.imag * p)
        err = max(err, abs(c * p - mp.mpc(re, im)) / max(1, abs(c * p)))
        gauss.append((int(re), int(im)))
    return pi, gauss, float(err)

pari('read("twc3.gp")')

def V2(p, objs):
    t0 = time.time(); e = (p - 1) // 2
    pi, gauss, err = kernel_poly(p)
    h = "+".join(f"({a}+({b})*y)/{p}*x^{j}" for j, (a, b) in enumerate(gauss))
    hp = pari(f"Mod(1,y^2+1)*({h})")
    assert all(int(pari(f"denominator(lift(polcoef({hp},{j})))")) in (1, p) for j in range(e + 1))
    D = pari(f"elldivpol(ellinit([-1,0]),{p})")
    divides = bool(pari(f"lift((Mod(1,y^2+1)*({D})) % ({hp})) == 0"))
    F = pari(f"v2field(lift({hp}), {p})"); N, Q, modpr, w, aut, lam = F
    nG = len(aut)
    lamset = sorted(int(x) for x in lam)
    squares = sorted({a * a % p for a in range(1, p)})
    res = dict(p=p, pi=pi, recog_err=err, divides_divpol=divides, nG=nG, lam_are_squares=lamset == squares,
               setup_s=round(time.time() - t0))
    for name, (coef, jets, Fk) in objs.items():
        # L = -sum_{m<=e} coef[m]/m * w^m
        Lstr = "+".join(f"({-coef[m] / m})*W^{m}" for m in range(1, e + 1))
        L = pari(f"nfalgtobasis({N}, subst({Lstr}, W, nfbasistoalg({N}, {w})))")
        rows = []
        for k in range(4, p - 2, 2):
            dg = [int(x) for x in pari("v2proj")(N, L, w, modpr, aut, lam, p, k, e)]
            low = all(x == 0 for x in dg[: k // 2]); ell = dg[k // 2]
            J = jets[k - 2]
            pred = (Fr(J, 2) if Fk is None else -Fk(k) * J / 2) / factorial(k)
            predm = pred.numerator * pow(pred.denominator, -1, p) % p
            rows.append(dict(k=k, low_zero=low, ell=ell, pred=predm, match=ell == predm, jet_div=J.numerator % p == 0))
        res[name] = rows
        print(f"  p={p} {name}: V2a {all(r['low_zero'] for r in rows)}, V2b/c {sum(r['match'] for r in rows)}/{len(rows)}, "
              f"zero classes k={[r['k'] for r in rows if r['ell'] == 0]}, jet-divisible k={[r['k'] for r in rows if r['jet_div']]} "
              f"({time.time()-t0:.0f}s)", flush=True)
    return res

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    out = {}
    if which in ("all", "V1"):
        v1 = []
        for p in sp.primerange(5, 401):
            Qp, c = V1(int(p))
            ok = len(Qp) == 1 and Qp[0] == 2 * c % p and ((c == 0) == (p % 4 == 3))
            v1.append((int(p), Qp[:3], c, ok))
        print("V1:", sum(r[3] for r in v1), "/", len(v1), "pass; failures:", [r for r in v1 if not r[3]])
        print("V1 sample (p, Q, c_p):", [(r[0], r[1], r[2]) for r in v1[:8]])
        out["V1"] = v1
    if which in ("all", "V2"):
        PR = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [13, 17, 29, 37, 41, 53, 61]
        J = (max(PR) - 1) // 2; NJ = max(PR)
        t0 = time.time()
        Un = untwisted(NJ + 2)
        s3, s7 = full_sums(3, J), full_sums(7, J)
        objs = {"U": ([None] + [8 * s7[m] - 48 * s3[m] for m in range(1, J + 1)], Un,
                      lambda k: 8 * (49 - 7 ** k) - 48 * (9 - 3 ** k))}
        for q in (3, 7, 11):
            b, B = twist_data(q, J, NJ); objs[f"T{q}"] = (b, B, None)
        print(f"exact data ready ({time.time()-t0:.0f}s)", flush=True)
        out["V2"] = []
        for p in PR:
            r = V2(p, objs); out["V2"].append(r)
            print(f"p={p}: pi={r['pi']} recog_err={r['recog_err']:.1e} divides={r['divides_divpol']} |G|={r['nG']} "
                  f"lambda=squares {r['lam_are_squares']}", flush=True)
    json.dump(out, open(f"twc3_{which}.json", "w"), indent=1, default=str)
