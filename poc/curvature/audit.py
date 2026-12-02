"""Audit of the manuscript plan's pending claims on the affine slice f(t) = F(t, 1), t in (0, 1).
K(u, v) = f'_-(t_v) - f'_+(t_u) computed exactly from twist-fan coefficients (no atomicity assumed);
atoms 2 q log coth F at mediants; W(u, v) = (q_u + q_v) Phi(T_u^-2, T_v^-2)."""
import mpmath as mp
mp.mp.dps = 400
BIG = mp.mpf(10) ** 120
F = lambda T: mp.acosh(T / 2)
def Phi(x, y): return (mp.sqrt(1 - 4*x) + mp.sqrt(1 - 4*y) - 1 - mp.sqrt(1 - 4*x - 4*y)) / 4
def fan(Ta, Tab, L):
    lam = mp.e ** L; # alpha + beta = Ta, alpha lam + beta / lam = Tab
    al = (Tab - Ta / lam) / (lam - 1 / lam); return al, Ta - al
def K(u, v, Tu, Tv, To, Tw):
    (pu, qu), (pv, qv) = u, v
    Lu, Lv = F(Tu), F(Tv)
    _, be_u = fan(Tv, To, Lu)                  # b = u, a = -v: T_a = T_v, T_{a+b} = T_{u-v} = T_o
    fp_u = -qv * Lu + qu * mp.log(be_u)
    al_v, _ = fan(Tu, Tw, Lv)                  # b = v, a = u: T_a = T_u, T_{a+b} = T_w
    fm_v = qu * Lv - qv * mp.log(al_v)
    return fm_v - fp_u
def atom(q, T): return 2 * q * mp.log(mp.coth(F(T)))
def run(name, X, Y, depth):
    Z = (X*Y + mp.sqrt(X**2 * Y**2 - 4*(X**2 + Y**2))) / 2
    root = ((0, 1), (1, 1), Y, Z, X)            # u = e1 (t=0), v = e0 + e1 (t=1), opposite e0
    lev = [root]; worst_c = mp.mpf(0); worst_kw = mp.mpf(0); worst_cons = mp.mpf(0); kw_at = None; c_at = None
    Kroot = None; atoms = mp.mpf(0); resid = []
    for d in range(depth):
        nxt = []; leafK = mp.mpf(0)
        for (u, v, Tu, Tv, To) in lev:
            if Tu * Tv > BIG:                       # frozen leaf: K < 1e-240, kept in the remainder
                Tw = Tu * Tv - To; leafK += K(u, v, Tu, Tv, To, Tw); nxt.append((u, v, Tu, Tv, To)); continue
            w = (u[0] + v[0], u[1] + v[1]); Tw = Tu * Tv - To
            k = K(u, v, Tu, Tv, To, Tw)
            if Kroot is None: Kroot = k
            Tw_l = Tu * Tw - Tv; Tw_r = Tw * Tv - Tu
            k1 = K(u, w, Tu, Tw, Tv, Tw_l); k2 = K(w, v, Tw, Tv, Tu, Tw_r)
            a = atom(w[1], Tw); atoms += a
            worst_cons = max(worst_cons, abs(k - k1 - k2 - a) / k)
            W = (u[1] + v[1]) * Phi(Tu**-2, Tv**-2)
            Wc = (u[1] + w[1]) * Phi(Tu**-2, Tw**-2) + (w[1] + v[1]) * Phi(Tw**-2, Tv**-2)
            if Wc / W > worst_c: worst_c, c_at = Wc / W, (u, v, d)
            if k / W > worst_kw: worst_kw, kw_at = k / W, (u, v, d)
            leafK += k1 + k2
            nxt += [(u, w, Tu, Tw, Tv), (w, v, Tw, Tv, Tu)]
        resid.append(leafK); lev = nxt
    print(f"\n{name}: traces (e0, e1, e0+e1) = ({mp.nstr(X,4)}, {mp.nstr(Y,4)}, {mp.nstr(Z,6)}), systole trace {mp.nstr(min(X,Y,Z),4)}")
    print(f"  conservation K = K_left + K_right + atom: max rel error {mp.nstr(worst_cons, 3)}")
    print(f"  pure atomicity: K(0,1) = {mp.nstr(Kroot, 15)}; atoms to depth {depth} = {mp.nstr(atoms, 15)}; leaf remainder by depth: "
          + ", ".join(mp.nstr(r, 3) for r in resid[::2]))
    print(f"  remainder ratio per level: " + ", ".join(mp.nstr(resid[i+1]/resid[i], 3) for i in range(0, depth - 1, 2)))
    print(f"  contraction  max W_children / W_parent = {mp.nstr(worst_c, 5)}  (claimed <= 0.5)  at {c_at}")
    print(f"  comparison   max K / W = {mp.nstr(worst_kw, 5)}  (claimed <= 9)  at {kw_at}")
for name, X, Y in [("modular", 3, 3), ("punctured (2.6, 4.1)", 2.6, 4.1), ("short systole 2.2", 2.2, 6.5), ("very short systole 2.05", 2.05, 9.5)]:
    run(name, mp.mpf(X), mp.mpf(Y), 12)
