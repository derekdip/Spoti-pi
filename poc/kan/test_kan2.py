import torch
from kan import KAN, train
from kan2 import CubicLayer, Spl, beta3, tangents
torch.manual_seed(0)
# two-scale relation: beta3(x) = sum_r c_r beta3(2x - r)
x = torch.linspace(-3, 3, 2001); c = [1/8, 4/8, 6/8, 4/8, 1/8]
rhs = sum(cr * beta3(2*x - r) for cr, r in zip(c, (-2, -1, 0, 1, 2)))
assert float((beta3(x) - rhs).abs().max()) < 1e-6
print("two-scale relation: OK")
# a full level reproduces a cubic on [0,1] (least squares, exact up to rounding)
u = torch.linspace(0, 1, 500, dtype=torch.float64); lev = [Spl(2, k) for k in range(-2, 11) if True]
B = torch.stack([beta3((u - s.k*s.h)/s.h) for s in lev], 1)
f = 1 - 2*u + 3*u**2 - 5*u**3
sol = torch.linalg.lstsq(B, f.unsqueeze(1)).solution
print("cubic reproduction by one level: max residual %.1e" % float((B @ sol).squeeze() - f).__abs__() if False else "cubic reproduction by one level: max residual %.1e" % float(((B @ sol).squeeze() - f).abs().max()))
X = torch.rand(400, 3); y = torch.sin(3*X[:, 0]) + X[:, 1]*X[:, 2]
net = KAN([CubicLayer(3, 4), CubicLayer(4, 1)]); train(net, X, y, 50)
r, T, keys = tangents(net, X, y)
li, i, j, s = keys[3]
with torch.no_grad(): f0 = net(X)
net.layers[li].add([(i, j, s)])
t = [n for n, a in enumerate(net.layers[li].hats[i][j]) if a.key == s.key][0]
with torch.no_grad():
    f1 = net(X); assert float((f1 - f0).abs().max()) == 0.0
    net.layers[li].c[i, j, t] += 1e-3; f2 = net(X)
fd = (f2 - f1) / 1e-3
assert float((fd - T[:, 3]).abs().max()) < 2e-2 * (1 + float(T[:, 3].abs().max()))
print("cubic: tangent = finite difference; adding a spline preserves the function: OK")
ch = Spl(0, 1).children(); print("children of (0,1):", [c.key for c in ch])
