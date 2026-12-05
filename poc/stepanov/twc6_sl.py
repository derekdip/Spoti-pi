"""Lemniscatic sine sl(z) (sl'' = -2 sl^3) and 1/sl mod p; wp = 1/sl^2."""
import json
def sl_series(p, N):
    a = [0] * (N + 1); a[1] = 1
    inv = lambda x: pow(x % p, -1, p)
    for n in range(2, N + 1):
        # [z^(n-2)] sl^3 using a[0..n-2]
        s2 = [0] * (n - 1)
        for i in range(n - 1):
            if a[i]:
                for j in range(n - 1 - i):
                    if a[j]: s2[i + j] = (s2[i + j] + a[i] * a[j]) % p
        c = sum(s2[i] * a[n - 2 - i] for i in range(n - 1)) % p
        a[n] = (-2 * c * inv(n * (n - 1))) % p if n % p and (n - 1) % p else None
        if a[n] is None: return a[:n]
    return a
def recip(p, a, N):
    # 1/sl = (1/z) * 1/(1 + a3 z^2 + ...): b[m] = coeff of z^(m-1)
    g = a[1:]  # sl/z coefficients g[0]=1
    b = [1] + [0] * N
    for m in range(1, N):
        b[m] = -sum(g[i] * b[m - i] for i in range(1, min(m, len(g) - 1) + 1)) % p
    return b  # 1/sl = sum_m b[m] z^(m-1)
if __name__ == "__main__":
    from twc5_lib import bvec
    for p in (61, 109, 397, 541):
        N = p - 2
        a = sl_series(p, N); b = recip(p, a, len(a))
        c = bvec(p)
        # consistency: wp = (1/sl)^2  -> coefficient of z^n (n>=1) = sum_{i+j=n+2} b[i] b[j]
        ok = all((sum(b[i] * b[n + 2 - i] for i in range(0, n + 3) if n + 2 - i < len(b) and i < len(b)) - c[n]) % p == 0 for n in c if n + 2 < len(b))
        Cz = [n for n in range(1, len(a)) if n % 4 == 1 and a[n] == 0]
        Dz = [m - 1 for m in range(2, len(b)) if (m - 1) % 4 == 3 and b[m] == 0]
        print(p, "wp=(1/sl)^2 check", ok, "| sl zero coeff degrees", Cz, "| 1/sl zero coeff degrees", Dz)
