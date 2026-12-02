"""TREE-1: positional encodings for trees in a small transformer. Compact (orthogonal) versus hyperbolic (SL2) free-group
encodings, with the hyperbolic one computed factorised in float32 or relative in float64.

Data: random full binary trees (every internal node has two children), a random token per node, the sequence is the
preorder (DFS) listing. Tasks, one label per node: the parent's token, the grandparent's token, the sibling's token
(class V = "none" where it does not exist). Train on trees of depth <= 4, test at depth exactly 4, 6 and 8.

Attention score between nodes a, b (per head): q_a^T  P(a, b)  k_b, with P(a, b) = A_a^-1 A_b and A_node the product of
generator matrices along the root-to-node path (left child G_L, right child G_R).
  seq       RoPE on the DFS index (P = rotation by index difference).
  dist      no rotation; additive bias -softplus(lambda_h) * treedist(a, b).
  compact   G_L, G_R in SO(16) per head, learned (matrix exponential of learned skew matrices); factorised (exact for
            orthogonal matrices: q' = A_a q, k' = A_b k).
  hyp32     per 2x2 block i of each head, G_L = [[1,0],[t_i,1]], G_R = [[1,t_i],[0,1]], t_i learned (init log-spaced
            0.1..2); factorised in float32: q' = A_a^-T q, k' = A_b k.
  hyp64     the same matrices, but P(a, b) = A_a^-1 A_b formed per pair in float64 and applied as a pair-wise bilinear form.
  hypnorm   hyp64 with each 2x2 relative block divided by its Frobenius norm / sqrt 2: direction kept, scores bounded.
            (Added after the seed-0 pilot, where hyp32 and hyp64 broke down at depth 8 and compact did not.)
  none      no positional information.
"""
from __future__ import annotations
import math, time
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as Fn

V, D_MODEL, HEADS, HDIM, LAYERS = 16, 64, 4, 16, 2
NONE = V


# ------------------------------------------------------------------ data
def random_tree(rng, max_depth, p, exact_depth=False):
    """Full binary tree in preorder. Returns parent[], side[], depth[] (preorder indices)."""
    while True:
        parent, side, depth = [-1], [-1], [0]
        def grow(i):
            if depth[i] < max_depth and rng.random() < p:
                for s in (0, 1):
                    j = len(parent); parent.append(i); side.append(s); depth.append(depth[i] + 1)
                    grow(j)
        grow(0)
        if not exact_depth or max(depth) == max_depth:
            return np.array(parent), np.array(side), np.array(depth)


def labels(parent, side, tok, task):
    n = len(parent); y = np.full(n, NONE)
    children = {}
    for i in range(1, n): children.setdefault(parent[i], []).append(i)
    for i in range(n):
        p = parent[i]
        if task == "parent" and p >= 0: y[i] = tok[p]
        elif task == "grandparent" and p >= 0 and parent[p] >= 0: y[i] = tok[parent[p]]
        elif task == "sibling" and p >= 0: y[i] = tok[[c for c in children[p] if c != i][0]]
    return y


def batch(rng, B, max_depth, task, p=0.6, exact=False):
    trees = [random_tree(rng, max_depth, p, exact) for _ in range(B)]
    N = max(len(t[0]) for t in trees)
    P = np.zeros((B, N), int); S = np.zeros((B, N), int); Dp = np.zeros((B, N), int)
    T = np.zeros((B, N), int); Y = np.full((B, N), -100); M = np.zeros((B, N), bool)
    for b, (par, sd, dep) in enumerate(trees):
        n = len(par); tok = rng.integers(0, V, n)
        P[b, :n] = np.maximum(par, 0); S[b, :n] = np.maximum(sd, 0); Dp[b, :n] = dep
        T[b, :n] = tok; Y[b, :n] = labels(par, sd, tok, task); M[b, :n] = True
        P[b, 0] = 0
    return {k: torch.tensor(v) for k, v in dict(parent=P, side=S, depth=Dp, tok=T, y=Y, mask=M).items()}


def tree_dist(parent, depth, mask):
    """(B, N, N) tree distances via ancestor tables."""
    B, N = parent.shape; Dm = int(depth.max()) + 1
    anc = torch.zeros(B, N, Dm, dtype=torch.long)                       # anc[..., k] = ancestor at depth k (or -1)
    anc[:] = -1
    idx = torch.arange(N).expand(B, N).clone(); d = depth.clone()
    for _ in range(Dm):
        ok = d >= 0
        anc.scatter_(2, d.clamp(min=0).unsqueeze(-1), torch.where(ok, idx, anc.gather(2, d.clamp(min=0).unsqueeze(-1)).squeeze(-1)).unsqueeze(-1))
        idx = torch.gather(parent, 1, idx); d = d - 1
    same = (anc.unsqueeze(2) == anc.unsqueeze(1)) & (anc.unsqueeze(2) >= 0)  # (B, N, N, Dm)
    lca_depth = same.long().sum(-1) - 1
    return depth.unsqueeze(2) + depth.unsqueeze(1) - 2 * lca_depth


# ------------------------------------------------------------------ path products
def path_products(G, parent, side, depth, dtype):
    """A_node = A_parent @ G[side], level by level. G: (2, H, K, m, m) -> A: (B, N, H, K, m, m)."""
    B, N = parent.shape; H, K, m = G.shape[1], G.shape[2], G.shape[3]
    A = torch.eye(m, dtype=dtype).expand(B, N, H, K, m, m).clone()
    for lev in range(1, int(depth.max()) + 1):
        sel = depth == lev
        if not sel.any(): continue
        bi, ni = sel.nonzero(as_tuple=True)
        A[bi, ni] = A[bi, parent[bi, ni]] @ G[side[bi, ni]]
    return A


class PE(nn.Module):
    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        if kind == "compact":
            self.W = nn.Parameter(torch.randn(2, HEADS, 1, HDIM, HDIM) * 0.15)
        if kind in ("hyp32", "hyp64", "hypnorm"):
            t = torch.logspace(math.log10(0.1), math.log10(2.0), HDIM // 2)
            self.t = nn.Parameter(t.repeat(HEADS, 1).clone())                # (H, K)
        if kind == "dist":
            self.lam = nn.Parameter(torch.zeros(HEADS))

    def gens(self, dtype):
        if self.kind == "compact":
            S = self.W - self.W.transpose(-1, -2)
            return torch.matrix_exp(S.to(dtype))                              # (2, H, 1, 16, 16)
        t = self.t.to(dtype); o = torch.ones_like(t); z = torch.zeros_like(t)
        GL = torch.stack([torch.stack([o, z], -1), torch.stack([t, o], -1)], -2)
        GR = torch.stack([torch.stack([o, t], -1), torch.stack([z, o], -1)], -2)
        return torch.stack([GL, GR])                                         # (2, H, K, 2, 2)

    def scores(self, q, k, data):
        """q, k: (B, H, N, HDIM) -> logits (B, H, N, N)."""
        B, H, N, _ = q.shape
        if self.kind in ("none", "dist"):
            s = q @ k.transpose(-1, -2)
            if self.kind == "dist":
                s = s - Fn.softplus(self.lam).view(1, H, 1, 1) * data["tdist"].unsqueeze(1).float()
            return s
        if self.kind == "seq":
            pos = torch.arange(N, dtype=torch.float32)
            fr = 100.0 ** (-torch.arange(0, HDIM, 2, dtype=torch.float32) / HDIM)
            ang = pos[:, None] * fr[None]; c, s_ = ang.cos(), ang.sin()
            def rot(x):
                x1, x2 = x[..., 0::2], x[..., 1::2]
                return torch.stack([x1 * c - x2 * s_, x1 * s_ + x2 * c], -1).flatten(-2)
            return rot(q) @ rot(k).transpose(-1, -2)
        if self.kind == "compact":
            A = path_products(self.gens(torch.float32), data["parent"], data["side"], data["depth"], torch.float32)[:, :, :, 0]  # (B,N,H,16,16)
            A = A.permute(0, 2, 1, 3, 4)                                     # (B,H,N,16,16)
            qq = (A @ q.unsqueeze(-1)).squeeze(-1); kk = (A @ k.unsqueeze(-1)).squeeze(-1)
            return qq @ kk.transpose(-1, -2)
        K = HDIM // 2
        qb, kb = q.view(B, H, N, K, 2), k.view(B, H, N, K, 2)
        if self.kind == "hyp32":
            A = path_products(self.gens(torch.float32), data["parent"], data["side"], data["depth"], torch.float32)  # (B,N,H,K,2,2)
            A = A.permute(0, 2, 1, 3, 4, 5)                                  # (B,H,N,K,2,2)
            Ainv_T = torch.linalg.inv(A).transpose(-1, -2)
            qq = (Ainv_T @ qb.unsqueeze(-1)).squeeze(-1); kk = (A @ kb.unsqueeze(-1)).squeeze(-1)
            return qq.reshape(B, H, N, HDIM) @ kk.reshape(B, H, N, HDIM).transpose(-1, -2)
        # hyp64: pairwise P(a, b) = A_a^-1 A_b in float64, then the bilinear form
        A = path_products(self.gens(torch.float64), data["parent"], data["side"], data["depth"], torch.float64)
        A = A.permute(0, 2, 1, 3, 4, 5)                                      # (B,H,N,K,2,2)
        Ainv = torch.linalg.inv(A)
        P = torch.einsum("bhakij,bhckjl->bhackil", Ainv, A)                  # (B,H,N,N,K,2,2)
        if self.kind == "hypnorm":                                            # bounded: P / (|P|_F / sqrt 2), identity unchanged
            P = P / (P.pow(2).sum((-1, -2), keepdim=True).sqrt() / math.sqrt(2.0))
        s = torch.einsum("bhaki,bhackil,bhckl->bhac", qb.double(), P, kb.double())
        return s.float()


class Block(nn.Module):
    def __init__(self, kind):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(D_MODEL), nn.LayerNorm(D_MODEL)
        self.qkv = nn.Linear(D_MODEL, 3 * D_MODEL); self.o = nn.Linear(D_MODEL, D_MODEL)
        self.mlp = nn.Sequential(nn.Linear(D_MODEL, 4 * D_MODEL), nn.GELU(), nn.Linear(4 * D_MODEL, D_MODEL))
        self.pe = PE(kind)

    def forward(self, x, data):
        B, N, _ = x.shape
        q, k, v = self.qkv(self.ln1(x)).view(B, N, 3, HEADS, HDIM).permute(2, 0, 3, 1, 4)
        s = self.pe.scores(q, k, data) / math.sqrt(HDIM)
        s = s.masked_fill(~data["mask"][:, None, None, :], float("-inf"))
        att = torch.softmax(s, -1)
        att = torch.nan_to_num(att)
        x = x + self.o((att @ v).transpose(1, 2).reshape(B, N, D_MODEL))
        return x + self.mlp(self.ln2(x))


class Net(nn.Module):
    def __init__(self, kind):
        super().__init__()
        self.emb = nn.Embedding(V, D_MODEL)
        self.blocks = nn.ModuleList([Block(kind) for _ in range(LAYERS)])
        self.ln = nn.LayerNorm(D_MODEL); self.out = nn.Linear(D_MODEL, V + 1)

    def forward(self, data):
        x = self.emb(data["tok"])
        for b in self.blocks: x = b(x, data)
        return self.out(self.ln(x))


def prep(d, kind):
    if kind == "dist":
        d["tdist"] = tree_dist(d["parent"], d["depth"], d["mask"])
    return d


def evaluate(net, kind, task, rng, depth, n_trees=64, bs=16):
    """Accuracy over nodes that have a real target, on trees of exactly this depth."""
    net.eval(); correct = total = 0; finite = True
    with torch.no_grad():
        for _ in range(n_trees // bs):
            d = prep(batch(rng, bs, depth, task, exact=True), kind)
            logits = net(d)
            if not torch.isfinite(logits).all(): finite = False
            sel = d["y"] != -100
            real = sel & (d["y"] != NONE)
            pred = logits.argmax(-1)
            correct += int((pred == d["y"])[real].sum()); total += int(real.sum())
    net.train()
    return correct / max(total, 1), finite


def run(kind, task, seed, steps=3000, bs=32, lr=3e-3, train_depth=4, test_depths=(4, 6, 8)):
    torch.manual_seed(seed); rng = np.random.default_rng(seed)
    net = Net(kind); opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.1)
    t0 = time.time(); losses = []
    for step in range(steps):
        d = prep(batch(rng, bs, train_depth, task), kind)
        logits = net(d)
        loss = Fn.cross_entropy(logits.reshape(-1, V + 1), d["y"].reshape(-1), ignore_index=-100)
        opt.zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0); opt.step(); sched.step()
        losses.append(float(loss.detach()))
    erng = np.random.default_rng(10_000 + seed)
    acc = {}
    for D in test_depths:
        a, fin = evaluate(net, kind, task, erng, D)
        acc[str(D)] = a; acc[f"finite_{D}"] = fin
    return dict(kind=kind, task=task, seed=seed, acc=acc, final_loss=float(np.mean(losses[-100:])), seconds=time.time() - t0)
