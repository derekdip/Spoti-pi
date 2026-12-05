"""TRIG-1 (docs/trig1-prereg.md): circle (sin) vs lemniscate (sl)."""
from fractions import Fraction as Fr
from math import factorial
from sympy import primerange
from lemniscate import lemniscate, v
from b4 import smul, sinv

def vf(x, p):
    if x == 0: return None
    return v(abs(x.numerator), p) - v(x.denominator, p)

def E_numbers(f_over_z, N):
    """f = z*S(z) with S(0)=1 (S given as series f/z). Returns {n: n (n-2)! [z^(n-2)](1/f^2 - 1/z^2) / 2^n}."""
    inv = sinv(smul(f_over_z, f_over_z, N), N)        # 1/S^2 ; 1/f^2 = z^-2 * inv
    return {n: Fr(n * factorial(n - 2), 2 ** n) * inv[n] for n in range(2, N + 1) if inv[n]}

if __name__ == "__main__":
    NA = 401; A = lemniscate(NA)
    sin_n = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
    res = {}
    for p, rate, lo, tag in ((3, 3 / 8, .85, "T1"), (7, 7 / 48, .75, "T2")):
        ratios = [v(A[n], p) / (rate * n) for n in range(301, NA + 1) if n % 4 == 1]
        sinv_ = {v(abs(sin_n(n)), p) for n in range(1, NA + 1) if sin_n(n)}
        res[tag] = min(ratios) >= lo and max(ratios) <= 1.05 and sinv_ == {0}
        print(f"{tag} p={p}: sl: v_p(A_n)/({rate:.4f} n) on n=301..401 in [{min(ratios):.3f}, {max(ratios):.3f}]; "
              f"sin: valuations {sinv_}  -> {'pass' if res[tag] else 'FAIL'}")
        print(f"     examples (n, v_p(A_n), rate*n): {[(n, v(A[n], p), round(rate * n, 1)) for n in (101, 201, 301, 401)]}")
    r5 = max(v(A[n], 5) / n for n in range(301, NA + 1) if n % 4 == 1)
    res["T3"] = r5 <= 0.1
    print(f"T3 p=5 (split): max v_5(A_n)/n on n=301..401 = {r5:.4f}; examples {[(n, v(A[n], 5)) for n in (101, 201, 301, 401)]}"
          f" -> {'pass' if res['T3'] else 'FAIL'}")
    N = 200
    fact = [factorial(k) for k in range(N + 3)]
    sl_over_z = [Fr(A[k + 1], fact[k + 1]) for k in range(N + 1)]
    sin_over_z = [Fr(sin_n(k + 1), fact[k + 1]) for k in range(N + 1)]
    Bs, Hs = E_numbers(sin_over_z, N), E_numbers(sl_over_z, N)
    ok = True
    for n, B in Bs.items():
        d = B.denominator
        ok &= (d % 3 == 0) and ((d % 7 == 0) == (n % 6 == 0))
    okH = True; firstH = []
    for n, H in Hs.items():
        d = H.denominator
        while d % 2 == 0: d //= 2
        pred = 1
        for p in primerange(5, n + 2):
            if p % 4 == 1 and n % (p - 1) == 0: pred *= p
        okH = okH and n % 4 == 0 and d == pred and H.denominator % 3 != 0 and H.denominator % 7 != 0
        if n <= 24: firstH.append((n, str(H)))
    res["T4"] = ok and okH
    print(f"T4: Bernoulli side ({len(Bs)} even n): von Staudt pattern for 3 and 7 holds: {ok}")
    print(f"    Hurwitz side ({len(Hs)} n, all = 0 mod 4: {all(n % 4 == 0 for n in Hs)}): odd denominator = prod of split p, (p-1)|n,"
          f" and no 3 or 7: {okH}")
    print(f"    first Hurwitz E_n: {firstH}")
    print(f"    compare B_n: {[(n, str(Bs[n])) for n in (4, 8, 12)]}")
    print("verdict:", res)
