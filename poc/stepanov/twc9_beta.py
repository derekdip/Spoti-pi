"""Parse twc9_ratio.log: factor the ideal (R^3) in Q(zeta12); report the exponents at primes above 2 and 3,
the p-part, and the remaining cofactor ideal (beta)^3 (positive part) and A-part (negative part)."""
import re, cypari2
pari = cypari2.Pari()
nf = pari.nfinit(pari("polcyclo(12,z)"))
for line in open("twc9_ratio.log"):
    m = re.match(r"(\d+) (\d+) (j=\d+/q=\d+) R\^3 = (.*?) \| norm", line)
    if not m:
        if "R^3 = 0" in line or "R=0" in line or "no relation" in line: print(line.strip()[:60])
        continue
    p, cls, tag, el = int(m[1]), int(m[2]), m[3], pari(m[4])
    if el == 0: print(p, cls, tag, "R^3 = 0  (ZERO)"); continue
    F = pari.idealfactor(nf, el); out = {"2": [], "3": [], "p": [], "beta": [], "A": []}
    for i in range(int(pari.matsize(F)[0])):
        P, e = F[i, 0], int(F[i, 1]); q = int(P[0]); f = int(P[3])
        key = "2" if q == 2 else "3" if q == 3 else "p" if q == p else ("beta" if e > 0 else "A")
        out[key].append((q, f, e))
    cube = all(e % 3 == 0 for _, _, e in out["beta"])
    print(p, cls, tag, {k: v for k, v in out.items() if v}, "beta-part is a cube" if cube else "beta-part NOT a cube")
