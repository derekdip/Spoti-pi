"""KAN-2: hierarchical cubic B-splines, refined best-first by residual share (function-preserving), stopped by the null.

Basis per edge: slope + an active set of cardinal cubic B-splines B_{j,k}(u) = beta3((u - k h_j)/h_j), h_j = 2^-(j+1),
restricted to those whose support meets (0, 1). Refining an active B_{j,k} offers its five two-scale children
B_{j+1, 2k-2 .. 2k+2} (beta3(x) = sum_r c_r beta3(2x - r), c = (1, 4, 6, 4, 1)/8), so the active set spans nested
spline spaces and a full level reproduces cubics: the order is O(h^4), as for the B-spline arms.
Initial candidates: level 0 (h = 1/2, k = -1..3). Selection, zero initialisation, training schedule, null statistics:
exactly the hat arms' (kan.run_hats), only the basis differs.
"""
from __future__ import annotations
import math
import torch
import kan as K
from kan import DT

def beta3(x):
    a = x.abs()
    return torch.where(a < 1, 2/3 - a**2 + a**3 / 2, torch.where(a < 2, (2 - a)**3 / 6, torch.zeros_like(a)))

def _meets(j, k):
    h = 2.0 ** -(j + 1); c = k * h
    return c - 2*h < 1 and c + 2*h > 0

class Spl:
    """A candidate or active cubic B-spline (level j, index k)."""
    __slots__ = ("j", "k")
    def __init__(self, j, k): self.j, self.k = j, k
    @property
    def key(self): return (self.j, self.k)
    @property
    def h(self): return 2.0 ** -(self.j + 1)
    def children(self):
        return [Spl(self.j + 1, 2*self.k + r) for r in (-2, -1, 0, 1, 2) if _meets(self.j + 1, 2*self.k + r)]

class CubicLayer(torch.nn.Module):
    def __init__(self, din, dout):
        super().__init__()
        self.din, self.dout, self.mode = din, dout, "cubic"
        self.hats = [[[] for _ in range(dout)] for _ in range(din)]          # active Spl lists (name kept for reuse)
        self.frontier = [[[Spl(0, k) for k in range(-1, 4)] for _ in range(dout)] for _ in range(din)]
        self.w = torch.nn.Parameter(torch.randn(din, dout, dtype=DT) * (1.0 / math.sqrt(din)))
        self.b = torch.nn.Parameter(torch.zeros(dout, dtype=DT))
        self._rebuild({})

    def _rebuild(self, old):
        H = max(1, max(len(self.hats[i][j]) for i in range(self.din) for j in range(self.dout)))
        C = torch.zeros(self.din, self.dout, H, dtype=DT); Hw = torch.ones_like(C); mask = torch.zeros_like(C); c = torch.zeros_like(C)
        for i in range(self.din):
            for j in range(self.dout):
                for t, s in enumerate(self.hats[i][j]):
                    C[i, j, t], Hw[i, j, t], mask[i, j, t] = s.k * s.h, s.h, 1.0
                    c[i, j, t] = old.get((i, j, s.key), 0.0)
        self.register_buffer("C", C); self.register_buffer("Hw", Hw); self.register_buffer("mask", mask)
        self.c = torch.nn.Parameter(c)

    def coef_dict(self):
        return {(i, j, s.key): float(self.c[i, j, t].detach()) for i in range(self.din) for j in range(self.dout)
                for t, s in enumerate(self.hats[i][j])}

    def add(self, items):
        old = self.coef_dict()
        for i, j, s in items:
            self.frontier[i][j] = [x for x in self.frontier[i][j] if x.key != s.key]
            self.hats[i][j].append(s)
            have = {x.key for x in self.hats[i][j]} | {x.key for x in self.frontier[i][j]}
            self.frontier[i][j] += [ch for ch in s.children() if ch.key not in have]
        self._rebuild(old)

    def basis(self, u):
        return beta3((u[:, :, None, None] - self.C) / self.Hw)

    def edges(self, u):
        return torch.einsum("nijh,ijh->nij", self.basis(u), self.c * self.mask) + u[:, :, None] * self.w

    def forward(self, u):
        return self.edges(u).sum(1) + self.b

    def nparams(self):
        return self.din * self.dout + sum(len(self.hats[i][j]) for i in range(self.din) for j in range(self.dout))

    def candidates(self):
        return [(i, j, s) for i in range(self.din) for j in range(self.dout) for s in self.frontier[i][j]]


def tangents(net, X, y):
    """kan.tangents for networks whose layers may be cubic: the candidate's column is D * basis value."""
    net.zero_grad()
    out, us, hs = net(X, keep=True)
    out.sum().backward()
    r = (y - out).detach(); cols, keys = [], []
    for li, layer in enumerate(net.layers):
        D = hs[li].grad.detach(); u = us[li].detach()
        for (i, j, s) in layer.candidates():
            if isinstance(s, Spl):
                v = beta3((u[:, i] - s.k * s.h) / s.h)
            else:
                l, m, rr = float(s.l), float(s.m), float(s.r)
                v = torch.clamp(torch.minimum((u[:, i] - l) / (m - l), (rr - u[:, i]) / (rr - m)), min=0)
            cols.append(D[:, j] * v); keys.append((li, i, j, s))
    net.zero_grad()
    return r, (torch.stack(cols, 1) if cols else torch.zeros(len(y), 0, dtype=DT)), keys


def run_cubic(task, budgets, H=5, steps0=600, steps=300, M_null=19):
    X, y, Xt, yt = task["Xtr"], task["ytr"], task["Xte"], task["yte"]
    d = X.shape[1]
    torch.manual_seed(task["seed"]); gen = torch.Generator().manual_seed(task["seed"] + 7)
    net = K.KAN([CubicLayer(d, H), CubicLayer(H, 1)])
    tr = K.train(net, X, y, steps0, K.LR0)
    stages, events = [], 0
    stages.append(dict(budget=None, params=net.nparams(), train_mse=tr, test_rmse=K.rmse(net, Xt, yt), width=H))
    for B in budgets:
        if net.nparams() >= B:
            stages.append(dict(stages[-1], budget=B)); continue
        r, T, keys = tangents(net, X, y)
        s = K.scores(r, T)
        rec = dict(budget=B, q_top=float(s.max()) if len(s) else 0.0, q_perp=K.q_perp(r, T), null=K.null_max(r, T, M_null, gen))
        k = max(0, B - net.nparams())
        order = torch.argsort(s, descending=True)[:k].tolist()
        per_layer = {}
        for o in order:
            li, i, j, sp = keys[o]; per_layer.setdefault(li, []).append((i, j, sp))
        for li, items in per_layer.items():
            net.layers[li].add(items)
        before = tr
        tr = K.train(net, X, y, steps, K.LR)
        if not math.isfinite(tr) or tr > 1.1 * before:
            events += 1
        rec.update(params=net.nparams(), train_mse=tr, test_rmse=K.rmse(net, Xt, yt), width=H, added=len(order))
        stages.append(rec)
    return dict(stages=stages, collapse_events=events)


def run_arm(task, arm, budgets):
    if arm == "cubic":
        return run_cubic(task, budgets)
    return K.run_arm(task, arm, budgets)
