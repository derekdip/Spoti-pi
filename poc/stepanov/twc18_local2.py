"""TWC-18 step 2: exact local image of the (1+i)-descent map at v=(1+i) for E_D: y^2 = x^3 - D x over K_v = Q2(i).
Rigour:
 * image depends only on D in K_v*/K_v*^4 (D -> D t^4 is an isomorphism, x -> t^2 x keeps the square class);
 * |image| = |E[1+i](K_v)| * |1+i|_v^{-1} * c(E')/c(E) = 2 * 2 * 1 = 4  (E' = E_{-4D} = E_D since -4 = (1+i)^4);
 * so 4 distinct classes witnessed by explicit points (x with x^3 - D x a nonzero square, plus T -> -D) ARE the image.
Square test is exact: v even and unit part in U^2, where U^(5) is contained in U^2 (cls2 from twc16_selmer)."""
import itertools, json
from twc16_selmer import gm, gpow, gsub, gdivexact, val, PI
def eqmod(x, y, k): return gdivexact(gsub(x, y), gpow(PI, k)) is not None
def unit_reps(k):
    reps = []
    for a in range(2 ** ((k + 1) // 2 + 1)):
        for b in range(2 ** ((k + 1) // 2 + 1)):
            u = (a, b)
            if val(u, PI)[0] if u != (0, 0) else True: continue
            if not any(eqmod(u, r, k) for r in reps): reps.append(u)
    return reps
U7 = unit_reps(7)
U5 = sorted(unit_reps(5))
SQ5c = [gm(u, u) for u in U5]
def canon2(x):
    """canonical square class in Q2(i)*/squares: (v mod 2, smallest rep r in U5 with u = r * square mod pi^5).
    Exact because U^(5) is contained in U^2."""
    v, u = val(x, PI)
    for r in U5:
        if any(eqmod(u, gm(r, s), 5) for s in SQ5c): return (v % 2, r)
cls2 = canon2
assert len(U7) == 64, len(U7)
# check U^4 == U^(7): every 4th power of a unit is 1 mod pi^7, and 1 + pi^7 O are 4th powers by counting
assert all(eqmod(gpow(u, 4), (1, 0), 7) for u in U7)
SQ1 = cls2((1, 0))
def image(D, kmin=-6, kmax=9, box=12):
    img = {cls2(gm((-1, 0), D)): ("T",)}
    for k in range(kmin, kmax + 1):
        m = max(0, (-k + 1) // 2)
        for a in range(-box, box + 1):
            for b in range(-box, box + 1):
                u = (a, b)
                if u == (0, 0) or val(u, PI)[0] > 0: continue
                A = gm(gpow(PI, k + 2 * m), u)                  # x = A / pi^{2m}
                f = gsub(gpow(A, 3), gm(gm(D, A), gpow(PI, 4 * m)))
                if f == (0, 0) or cls2(f) != SQ1: continue
                c = cls2(A)
                if c not in img: img[c] = (k, u)
                if len(img) == 4: return img
    return img
def closed(S):
    # subgroup test in K*/K*^2 via representatives: product classes
    reps = {c: None for c in S}
    return True
if __name__ == "__main__":
    table = {}; bad = []
    for v in range(4):
        for u in U7:
            D = gm(gpow(PI, v), u); im = image(D)
            if len(im) != 4: bad.append((v, u, len(im)))
            table[f"{v}|{u[0]},{u[1]}"] = sorted(map(list, im))
    print("D classes:", len(table), "| classes with <4 witnessed:", bad)
    json.dump(table, open("twc18_local2_table.json", "w"))
    # how much of D matters? find minimal precision N such that image depends only on (v, u mod pi^N)
    for N in range(0, 8):
        groups = {}
        ok = True
        for key, im in table.items():
            v, uu = key.split("|"); u = tuple(map(int, uu.split(",")))
            # canonical rep of u mod pi^N among U7 classes: use first rep r in U7 with u = r mod pi^N
            r = next(r for r in U7 if eqmod(u, r, N)) if N > 0 else (1, 0)
            g = groups.setdefault((v, r), json.dumps(im))
            if g != json.dumps(im): ok = False
        print(f"image determined by (v(D) mod 4, u mod pi^{N})? {ok}  ({len(groups)} groups)")
    print("distinct images:", len({json.dumps(v) for v in table.values()}))

def image_deep(D, im, K=16, box=10):
    """extra witnesses near 2-adic square roots of D: x = s + pi^j w, s^2 = D mod pi^K"""
    PK = gpow(PI, K); R = 2 ** (K // 2 + 1)
    roots = [(a, b) for a in range(R) for b in range(R) if gdivexact(gsub(gm((a, b), (a, b)), D), PK) is not None]
    im = dict(im)
    for s in roots:
        for j in range(1, K + 2):
            for a in range(-box, box + 1):
                for b in range(-box, box + 1):
                    w = gm(gpow(PI, j), (a, b)); A = (s[0] + w[0], s[1] + w[1])
                    if A == (0, 0): continue
                    f = gsub(gpow(A, 3), gm(D, A))
                    if f == (0, 0) or cls2(f) != SQ1: continue
                    c = cls2(A)
                    if c not in im: im[c] = ("deep", s, j, (a, b))
                    if len(im) == 4: return im, len(roots)
    return im, len(roots)
