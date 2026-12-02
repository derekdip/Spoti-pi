import math, torch
from fractions import Fraction as F
from kan import KAN, HatLayer, Interval, tangents, add_hidden, spline_net, refit, train, rmse
torch.manual_seed(0)
X = torch.rand(500, 3); y = torch.sin(3 * X[:, 0]) + X[:, 1] * X[:, 2]
# 1. Farey mediants and dyadic midpoints
iv = Interval(F(0), F(1), "farey"); seq = [iv.m]
a, b = iv.children("farey"); seq += [a.m, b.m]; seq += [c.m for c in a.children("farey") + b.children("farey")]
assert seq == [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(2, 5), F(3, 5), F(3, 4)], seq
d = Interval(F(0), F(1), "dyadic"); assert [c.m for c in d.children("dyadic")] == [F(1, 4), F(3, 4)]
mx = Interval(F(0), F(1), "mixed"); ch = mx.children("mixed")
assert [(c.l, c.r, c.m) for c in ch] == [(F(0), F(1, 2), F(1, 4)), (F(0), F(1, 2), F(1, 3)), (F(1, 2), F(1), F(3, 4)), (F(1, 2), F(1), F(2, 3))]
print("Farey splits 1/2, 1/3, 2/3, 1/4, 2/5, 3/5, 3/4; dyadic splits midpoints; mixed offers both: OK")
for mode in ("dyadic", "farey", "mixed"):
    net = KAN([HatLayer(3, 4, mode), HatLayer(4, 1, mode)]); train(net, X, y, 50)
    # 2. tangents match finite differences of the output in a candidate's coefficient
    r, T, keys = tangents(net, X, y)
    li, i, j, ivc = keys[5]
    with torch.no_grad(): f0 = net(X)
    net.layers[li].add([(i, j, ivc)])
    h = [k for k, v in enumerate(net.layers[li].hats[i][j]) if v is ivc][0]
    with torch.no_grad():
        f1 = net(X); assert float((f1 - f0).abs().max()) == 0.0          # 3. adding a hat preserves the function
        net.layers[li].c[i, j, h] += 1e-3; f2 = net(X)
    fd = (f2 - f1) / 1e-3
    assert float((fd - T[:, 5]).abs().max()) < 2e-2 * (1 + float(T[:, 5].abs().max())), float((fd - T[:, 5]).abs().max())
    # 4. growth preserves the function
    with torch.no_grad(): g0 = net(X)
    add_hidden(net, torch.Generator().manual_seed(1))
    with torch.no_grad(): g1 = net(X)
    assert float((g1 - g0).abs().max()) < 1e-6 and net.layers[0].dout == 5
    print(mode, ": tangent = finite difference, add-hat and add-node preserve the function: OK")
# 5. spline refit transfers the function
old = spline_net(3, 4, 3); train(old, X, y, 200); new = spline_net(3, 4, 12); refit(old, new, X)
with torch.no_grad(): e = float((old(X) - new(X)).abs().max())
print("spline grid extension 3 -> 12: max change in output %.1e" % e); assert e < 1e-2
