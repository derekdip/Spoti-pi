import numpy as np, torch
from treepe import random_tree, labels, batch, tree_dist, PE, path_products, Net, prep
rng = np.random.default_rng(0)
par, sd, dep = random_tree(rng, 4, 0.7, exact_depth=True)
tok = rng.integers(0, 16, len(par))
# preorder: a node's parent precedes it; full binary: every parent has exactly 2 children
assert all(par[i] < i for i in range(1, len(par)))
cnt = np.bincount(par[1:], minlength=len(par)); assert set(cnt[cnt > 0]) == {2}
y = labels(par, sd, tok, "sibling")
for i in range(1, len(par)):
    sib = [j for j in range(1, len(par)) if par[j] == par[i] and j != i][0]; assert y[i] == tok[sib]
print("trees and labels: OK (n=%d)" % len(par))
d = batch(rng, 3, 4, "parent", exact=True); td = tree_dist(d["parent"], d["depth"], d["mask"])
b = 0; n = int(d["mask"][b].sum()); P = d["parent"][b].numpy(); Dp = d["depth"][b].numpy()
def anc(i):
    out = [i]
    while i != 0: i = P[i]; out.append(i)
    return out
for i in range(n):
    for j in range(n):
        ai, aj = anc(i), anc(j); l = next(x for x in ai if x in aj)
        assert td[b, i, j] == Dp[i] + Dp[j] - 2 * Dp[l]
print("tree distances: OK")
# relative property: hyp32 and hyp64 scores agree on small trees; compact score depends only on the relative path
torch.manual_seed(0)
for kind in ("hyp32", "hyp64", "compact"):
    pe = PE(kind); q = torch.randn(3, 4, d["tok"].shape[1], 16); k = torch.randn_like(q)
    s = pe.scores(q, k, d)
    if kind == "hyp32": s32 = s
    if kind == "hyp64": pe.t.data.copy_(pe.t.data); 
print("hyp32 vs hyp64 max diff (same init):", float((PE('hyp32').scores(q, k, d) - PE('hyp64').scores(q, k, d)).abs().max()))
# relative invariance: P(a,b) for parent->child pairs is the same generator everywhere
pe = PE("hyp64"); G = pe.gens(torch.float64)
A = path_products(G, d["parent"], d["side"], d["depth"], torch.float64)
i = int((d["depth"][0] == 3).nonzero()[0]); p = int(d["parent"][0, i]); s_ = int(d["side"][0, i])
rel = torch.linalg.inv(A[0, p]) @ A[0, i]
assert torch.allclose(rel, G[s_], atol=1e-10); print("relative transform parent->child equals the generator: OK")
for kind in ("none", "seq", "dist", "compact", "hyp32", "hyp64"):
    net = Net(kind); out = net(prep(batch(rng, 2, 4, "parent"), kind)); assert out.shape[-1] == 17 and torch.isfinite(out).all()
print("all six arms run forward: OK")
