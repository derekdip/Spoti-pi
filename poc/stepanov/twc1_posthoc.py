"""TWC-1 post-hoc (not preregistered): residue classes of the shared split primes, and the rate at the conductor."""
import json
from math import floor
d = json.load(open("twc1.json"))
bad = {k: [tuple(x) for x in v] for k, v in d["bad"].items()}
for p in (53, 61, 89, 109, 197, 241):
    print(p, {k: sorted({n % (p - 1) for q, n in b if q == p}) for k, b in bad.items()})
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import twc1
    from twc_pilot import v
    T = {q: twc1.twisted(q, twc1.Ppolys(twc1.NMAX)) for q in (3, 7, 11)}
for q in (3, 7, 11):
    ns = list(range(2, twc1.NMAX + 1, 4))
    dev = [v(T[q][n], q) - floor(n * q / (q * q - 1)) for n in ns]
    print(f"conductor q={q}: v_q(T_q,n) - floor(nq/(q^2-1)): min {min(dev)}, max {max(dev)}, share zero {sum(x == 0 for x in dev)/len(dev):.2f}")
