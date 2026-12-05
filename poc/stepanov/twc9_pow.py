import sys
import mpmath as mp, cypari2
mp.mp.dps = 110
import twc9_egs; mp.mp.dps = 110
twc9_egs.VP = mp.gamma(mp.mpf(1)/4) ** 2 / (2 * mp.sqrt(2 * mp.pi))
from twc9_egs import sums, primary
pari = cypari2.Pari(); pari.set_real_precision(110)
nf = pari.nfinit(pari("polcyclo(12,z)"))
z = [mp.expjpi(mp.mpf(2 * e) / 12) for e in range(4)]
for p in [int(x) for x in sys.argv[1].split(",")]:
    S = sums(p); a, b = primary(p)
    for j in range(1, 12):
        if abs(S[j]) < mp.mpf(10) ** -100: continue
        res = None
        for n in (1, 2, 3, 4, 6, 12):
            v = S[j] ** n
            vec = pari([pari.complex(mp.nstr(w.real, 105), mp.nstr(w.imag, 105)) for w in [v] + z])
            ld = [int(c) for c in pari.lindep(vec)]
            if ld[0] and max(abs(c) for c in ld) < 10**22:
                el = pari("(-(%d + %d*z + %d*z^2 + %d*z^3))/%d" % (ld[1], ld[2], ld[3], ld[4], ld[0]))
                res = (n, el, pari.factor(pari.nfeltnorm(nf, el))); break
        print(p, j, "|S|/sqrtp=%.3f" % float(abs(S[j]) / mp.sqrt(p)), res, flush=True)
