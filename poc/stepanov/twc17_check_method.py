"""Method validation only (no outcome data): local image sizes, and a positive control.
Control: D = 2, y^2 = x^3 - 2x has the point (2,2) of infinite order over Q, so s >= 1 is required (S = {1+i})."""
from twc17_selmer import selmer
from twc14_quartic import find_D
from twc7_lfun import primary
print("control D=2:", selmer((2, 0), []))
print("control D=1+... D=-2:", selmer((-2, 0), []))
for p in (13, 37, 61, 73, 97, 109, 157, 181, 193):
    Ds = find_D(p); lam = primary(p)
    for j in (3, 9):
        r = selmer(Ds[j][0], [(lam, p)])
        print(p, j, len(Ds[j]), "sizes", r["sizes"], "valid", r["valid"])
