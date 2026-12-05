from math import comb
def bvec(p):
    """c[n] = coefficient of z^n in wp - z^-2 mod p, n even, n <= p-5."""
    inv = lambda x: pow(x % p, -1, p)
    b = [0, inv(5), 0]
    for k in range(3, (p - 3) // 2):
        b.append(3 * sum(b[j] * b[k - 1 - j] for j in range(1, k - 1)) * inv((2 * k + 3) * (k - 2)) % p)
    return {2 * k: b[k] for k in range(1, len(b))}
def fact(n, p):
    r = 1
    for i in range(2, n + 1): r = r * i % p
    return r
def hasse(p):
    m = (p - 1) // 2; return (-1) ** (m // 2) * comb(m, m // 2) % p
