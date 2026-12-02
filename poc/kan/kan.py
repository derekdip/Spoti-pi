"""KAN-1: small Kolmogorov-Arnold networks with five ways to spend a parameter budget.

Network [d, H, 1]. Every edge carries a slope w and a one-dimensional basis expansion of its input u in [0, 1]:
    phi_ij(u) = w_ij u + sum_k c_ijk B_k(u),         node h_j = sum_i phi_ij(u_i) + b_j.
First-layer inputs are mapped to [0, 1] by the task's domain; hidden inputs are u = sigmoid(h). The squashing, the
optimiser and the step counts are identical across arms; only the basis and how it grows differ.

Arms
  uniform   cubic B-splines on a uniform grid, extended by least-squares refit from G to G' (as pykan does).
  quantile  cubic B-splines with interior knots at quantiles of each edge input, refit the same way, with the
            revert guard of the ICML 2026 grid-adaptation study (a stage that raises the training loss is undone).
  dyadic    hierarchical hat functions: each hat's support is its parent interval, split at the midpoint.
            Refined best-first: candidates are the children of present hats; each is scored by the share of the
            training residual its tangent explains (RGRE's diagnosis), the top ones are added with coefficient
            zero (the network's function is unchanged at the moment of growth), then the network is retrained.
  farey     the same, split at the mediant of the interval's endpoints as fractions (Stern-Brocot tree).
  mixed     both split points (midpoint and mediant) offered as competing candidates; the score decides.
  full      mixed refinement plus growth: when the residual has structure (its top share exceeds every one of 19
            shuffles, the RGRE-ML-3 null) and the share orthogonal to every candidate tangent (q_perp) exceeds
            tau = 0.5834 (RGRE's frozen threshold), a hidden node is added first (output edge at zero:
            function-preserving). Starts at width 2, at most 10.
  (dyadic, farey, mixed and full record the null at every stage, so the stopping rule is read off afterwards.)
Budget = number of trainable basis and slope coefficients (node biases excluded; identical across arms).
"""
from __future__ import annotations
import math
from fractions import Fraction
import numpy as np
import torch

TAU = 0.5834
DT = torch.float32


# ------------------------------------------------------------------ bases
def bspline_basis(u, knots, k=3):
    """u (N, D), knots (D, K + k + 1) -> (N, D, K) cubic B-spline basis (Cox-de Boor)."""
    t = knots.unsqueeze(0)                                        # (1, D, T)
    x = torch.clamp(u, 0.0, 1.0 - 1e-6).unsqueeze(-1)             # (N, D, 1); [0, 1) so the right end is covered
    B = ((x >= t[..., :-1]) & (x < t[..., 1:])).to(u.dtype)
    for p in range(1, k + 1):
        d1 = t[..., p:-1] - t[..., :-p - 1]; d2 = t[..., p + 1:] - t[..., 1:-p]
        a = torch.where(d1 > 0, (x - t[..., :-p - 1]) / torch.where(d1 > 0, d1, 1), 0)
        b = torch.where(d2 > 0, (t[..., p + 1:] - x) / torch.where(d2 > 0, d2, 1), 0)
        B = a * B[..., :-1] + b * B[..., 1:]
    return B


def make_knots(G, D, k=3, interior=None):
    """Knot vectors (D, G + 2k + 1) on [0, 1]: uniform, or with given interior knots (D, G - 1)."""
    if interior is None:
        g = torch.linspace(0, 1, G + 1, dtype=DT).repeat(D, 1)
    else:
        g = torch.cat([torch.zeros(D, 1, dtype=DT), interior, torch.ones(D, 1, dtype=DT)], 1)
    h = (g[:, -1:] - g[:, :1]) / G
    left = g[:, :1] - h * torch.arange(k, 0, -1, dtype=DT)
    right = g[:, -1:] + h * torch.arange(1, k + 1, dtype=DT)
    return torch.cat([left, g, right], 1)


def hat_eval(u, L, M, R):
    """u (N, Din), L/M/R (Din, Dout, H) -> (N, Din, Dout, H)."""
    x = u[:, :, None, None]
    up = (x - L) / (M - L); dn = (R - x) / (R - M)
    return torch.clamp(torch.minimum(up, dn), min=0)


class Interval:
    """A hat's support [l, r] with split point m. Exact fractions so that Farey mediants stay exact.
    mode 'dyadic' splits at the midpoint, 'farey' at the mediant; 'mixed' offers both as competing candidates
    (identical when they coincide) and the residual score decides which one is added."""
    __slots__ = ("l", "r", "m")

    def __init__(self, l, r, mode, m=None):
        self.l, self.r = l, r
        if m is not None:
            self.m = m
        elif mode == "farey":
            self.m = Fraction(l.numerator + r.numerator, l.denominator + r.denominator)
        else:
            self.m = (l + r) / 2

    def children(self, mode):
        out = []
        for l, r in ((self.l, self.m), (self.m, self.r)):
            if mode == "mixed":
                mid = (l + r) / 2
                med = Fraction(l.numerator + r.numerator, l.denominator + r.denominator)
                out.append(Interval(l, r, mode, mid))
                if med != mid:
                    out.append(Interval(l, r, mode, med))
            else:
                out.append(Interval(l, r, mode))
        return out


# ------------------------------------------------------------------ layers
class SplineLayer(torch.nn.Module):
    def __init__(self, din, dout, G, k=3, interior=None):
        super().__init__()
        self.din, self.dout, self.G, self.k = din, dout, G, k
        self.register_buffer("knots", make_knots(G, din, k, interior))
        self.c = torch.nn.Parameter(torch.zeros(din, dout, G + k, dtype=DT))
        self.w = torch.nn.Parameter(torch.randn(din, dout, dtype=DT) * (1.0 / math.sqrt(din)))
        self.b = torch.nn.Parameter(torch.zeros(dout, dtype=DT))

    def edges(self, u):                                            # (N, Din, Dout)
        B = bspline_basis(u, self.knots, self.k)                   # (N, Din, K)
        return torch.einsum("nik,ijk->nij", B, self.c) + u[:, :, None] * self.w

    def forward(self, u):
        return self.edges(u).sum(1) + self.b

    def nparams(self):
        return self.din * self.dout * (self.G + self.k + 1)


class HatLayer(torch.nn.Module):
    """Per edge: slope + a variable set of hierarchical hats (padded to a common count, padding masked)."""

    def __init__(self, din, dout, mode):
        super().__init__()
        self.din, self.dout, self.mode = din, dout, mode
        self.hats = [[[] for _ in range(dout)] for _ in range(din)]        # lists of Interval
        root = Interval(Fraction(0), Fraction(1), mode)
        self.frontier = [[[root] for _ in range(dout)] for _ in range(din)]
        self.w = torch.nn.Parameter(torch.randn(din, dout, dtype=DT) * (1.0 / math.sqrt(din)))
        self.b = torch.nn.Parameter(torch.zeros(dout, dtype=DT))
        self._rebuild({})

    def _rebuild(self, old):
        H = max(1, max(len(self.hats[i][j]) for i in range(self.din) for j in range(self.dout)))
        L = torch.zeros(self.din, self.dout, H, dtype=DT); M = torch.full_like(L, 0.5); R = torch.ones_like(L)
        mask = torch.zeros_like(L); c = torch.zeros_like(L)
        for i in range(self.din):
            for j in range(self.dout):
                for h, iv in enumerate(self.hats[i][j]):
                    L[i, j, h], M[i, j, h], R[i, j, h] = float(iv.l), float(iv.m), float(iv.r)
                    mask[i, j, h] = 1.0
                    c[i, j, h] = old.get((i, j, iv.l, iv.r), 0.0)
        self.register_buffer("L", L); self.register_buffer("M", M); self.register_buffer("R", R)
        self.register_buffer("mask", mask)
        self.c = torch.nn.Parameter(c)

    def coef_dict(self):
        out = {}
        for i in range(self.din):
            for j in range(self.dout):
                for h, iv in enumerate(self.hats[i][j]):
                    out[(i, j, iv.l, iv.r)] = float(self.c[i, j, h].detach())
        return out

    def add(self, items):
        """items: list of (i, j, Interval) taken from the frontier; added with coefficient 0."""
        old = self.coef_dict()
        for i, j, iv in items:
            # remove the candidate and, in mixed mode, its twin on the same interval
            self.frontier[i][j] = [c for c in self.frontier[i][j] if not (c.l == iv.l and c.r == iv.r)]
            self.hats[i][j].append(iv)
            self.frontier[i][j].extend(iv.children(self.mode))
        self._rebuild(old)

    def edges(self, u):
        return torch.einsum("nijh,ijh->nij", hat_eval(u, self.L, self.M, self.R), self.c * self.mask) + u[:, :, None] * self.w

    def forward(self, u):
        return self.edges(u).sum(1) + self.b

    def nparams(self):
        return self.din * self.dout + sum(len(self.hats[i][j]) for i in range(self.din) for j in range(self.dout))

    def candidates(self):
        return [(i, j, iv) for i in range(self.din) for j in range(self.dout) for iv in self.frontier[i][j]]


class KAN(torch.nn.Module):
    def __init__(self, layers):
        super().__init__()
        self.layers = torch.nn.ModuleList(layers)

    def forward(self, x, keep=False):
        u = x; us, hs = [], []
        for li, layer in enumerate(self.layers):
            us.append(u)
            h = layer(u)
            if keep:
                h.retain_grad()
            hs.append(h)
            u = torch.sigmoid(h) if li < len(self.layers) - 1 else h
        out = u[:, 0]
        return (out, us, hs) if keep else out

    def nparams(self):
        return sum(l.nparams() for l in self.layers)


# ------------------------------------------------------------------ training
def train(net, X, y, steps, lr=1e-2):
    opt = torch.optim.Adam(net.parameters(), lr=lr)
    for _ in range(steps):
        opt.zero_grad()
        loss = torch.mean((net(X) - y) ** 2)
        loss.backward()
        opt.step()
    with torch.no_grad():
        return float(torch.mean((net(X) - y) ** 2))


def rmse(net, X, y):
    with torch.no_grad():
        v = float(torch.sqrt(torch.mean((net(X) - y) ** 2)))
    return v if math.isfinite(v) else float("inf")


# ------------------------------------------------------------------ spline arms
def spline_net(d, H, G, interior=None):
    return KAN([SplineLayer(d, H, G, interior=None if interior is None else interior[0]),
                SplineLayer(H, 1, G, interior=None if interior is None else interior[1])])


def quantile_interior(u, G):
    q = torch.linspace(0, 1, G + 1, dtype=DT)[1:-1]
    if G <= 1:
        return torch.zeros(u.shape[1], 0, dtype=DT)
    return torch.quantile(u, q, dim=0).T.contiguous()             # (D, G - 1)


def refit(old, new, X):
    """Least-squares transfer of every edge function from old to new spline layers (pykan's grid extension)."""
    with torch.no_grad():
        u = X
        for lo, ln in zip(old.layers, new.layers):
            E = lo.edges(u)                                        # (N, Din, Dout)
            Bn = bspline_basis(u, ln.knots, ln.k)                  # (N, Din, K)
            ln.w.copy_(lo.w); ln.b.copy_(lo.b)
            target = E - u[:, :, None] * lo.w
            for i in range(ln.din):
                A = Bn[:, i, :].double(); T = target[:, i, :].double()
                sol = torch.linalg.lstsq(A, T, rcond=None, driver="gelsd").solution    # (K, Dout)
                ln.c[i] = sol.T.to(DT)
            h = lo(u)
            u = torch.sigmoid(h)


def run_spline(task, arm, budgets, H, steps0, steps):
    X, y, Xt, yt = task["Xtr"], task["ytr"], task["Xte"], task["yte"]
    d = X.shape[1]; E = d * H + H
    stages, events = [], 0
    net, prev_train = None, None
    for B in budgets:
        G = max(1, int(round(B / E)) - 4)                          # params per edge = G + 3 + 1
        if net is None:
            interior = None
            if arm == "quantile":
                interior = (quantile_interior(X, G), None)
            torch.manual_seed(task["seed"])
            new = spline_net(d, H, G, interior)
            if arm == "quantile":
                with torch.no_grad():
                    hid = torch.sigmoid(new.layers[0](X))
                new.layers[1].knots.copy_(make_knots(G, H, 3, quantile_interior(hid, G)))
            tr = train(new, X, y, steps0, LR0)
        else:
            if arm == "quantile":
                with torch.no_grad():
                    hid = torch.sigmoid(net.layers[0](X))
                new = spline_net(d, H, G, (quantile_interior(X, G), quantile_interior(hid, G)))
            else:
                new = spline_net(d, H, G)
            refit(net, new, X)
            tr = train(new, X, y, steps, LR)
            if prev_train is not None and (not math.isfinite(tr) or tr > 1.1 * prev_train):
                events += 1                                         # a collapse event, counted before any guard
            if arm == "quantile" and (not math.isfinite(tr) or tr > prev_train):
                new = net; tr = prev_train                          # revert guard
        net, prev_train = new, tr
        stages.append(dict(budget=B, params=net.nparams(), train_mse=tr, test_rmse=rmse(net, Xt, yt),
                           G=getattr(net.layers[0], "G", None)))
    return dict(stages=stages, collapse_events=events)


# ------------------------------------------------------------------ hat arms
def tangents(net, X, y):
    """Residual r, and for every frontier candidate (layer, i, j, Interval) its tangent column d f / d c."""
    net.zero_grad()
    out, us, hs = net(X, keep=True)
    out.sum().backward()
    r = (y - out).detach()
    cols, keys = [], []
    for li, layer in enumerate(net.layers):
        D = hs[li].grad.detach()                                   # (N, Dout): d f_n / d h_lj
        u = us[li].detach()
        for (i, j, iv) in layer.candidates():
            l, m, rr = float(iv.l), float(iv.m), float(iv.r)
            hv = torch.clamp(torch.minimum((u[:, i] - l) / (m - l), (rr - u[:, i]) / (rr - m)), min=0)
            cols.append(D[:, j] * hv); keys.append((li, i, j, iv))
    net.zero_grad()
    T = torch.stack(cols, 1) if cols else torch.zeros(len(y), 0, dtype=DT)
    return r, T, keys


def scores(r, T):
    num = (T.T @ r) ** 2
    den = (T ** 2).sum(0) * (r @ r) + 1e-30
    return num / den


def q_perp(r, T, cap=400):
    if T.shape[1] == 0:
        return 1.0
    s = scores(r, T)
    idx = torch.argsort(s, descending=True)[:cap]
    A = T[:, idx].double()
    norms = torch.linalg.norm(A, dim=0); keep = norms > 1e-12
    A = A[:, keep] / norms[keep]
    if A.shape[1] == 0:
        return 1.0
    Q, _ = torch.linalg.qr(A)
    rr = r.double()
    return float(1 - ((Q.T @ rr) ** 2).sum() / (rr @ rr))


def null_max(r, T, M, gen):
    """Largest single-candidate share on M shuffles of the residual (the RGRE-ML-3 null)."""
    out = []
    for _ in range(M):
        rp = r[torch.randperm(len(r), generator=gen)]
        out.append(float(scores(rp, T).max()) if T.shape[1] else 0.0)
    return out


def add_hidden(net, gen):
    """Function-preserving growth: one more hidden node; its output edge starts at zero."""
    l0, l1 = net.layers
    old0, old1 = l0.coef_dict(), l1.coef_dict()
    n0 = HatLayer(l0.din, l0.dout + 1, l0.mode); n1 = HatLayer(l1.din + 1, 1, l1.mode)
    for i in range(l0.din):
        for j in range(l0.dout):
            n0.hats[i][j] = l0.hats[i][j]; n0.frontier[i][j] = l0.frontier[i][j]
    for i in range(l1.din):
        n1.hats[i][0] = l1.hats[i][0]; n1.frontier[i][0] = l1.frontier[i][0]
    n0._rebuild(old0); n1._rebuild(old1)
    with torch.no_grad():
        n0.w[:, :-1] = l0.w; n0.b[:-1] = l0.b
        n0.w[:, -1] = torch.randn(l0.din, generator=gen, dtype=DT) / math.sqrt(l0.din)
        n1.w[:-1] = l1.w; n1.w[-1] = 0.0; n1.b.copy_(l1.b)
    net.layers = torch.nn.ModuleList([n0, n1])


def run_hats(task, arm, budgets, H, steps0, steps, M_null=19, H_max=10):
    X, y, Xt, yt = task["Xtr"], task["ytr"], task["Xte"], task["yte"]
    d = X.shape[1]
    mode = {"dyadic": "dyadic", "farey": "farey", "mixed": "mixed", "full": "mixed"}[arm]
    torch.manual_seed(task["seed"]); gen = torch.Generator().manual_seed(task["seed"] + 7)
    width = 2 if arm == "full" else H
    net = KAN([HatLayer(d, width, mode), HatLayer(width, 1, mode)])
    tr = train(net, X, y, steps0, LR0)
    stages, events, prev = [], 0, tr
    stages.append(dict(budget=None, params=net.nparams(), train_mse=tr, test_rmse=rmse(net, Xt, yt), width=width))
    for B in budgets:
        if net.nparams() >= B:
            stages.append(dict(stages[-1], budget=B)); continue
        r, T, keys = tangents(net, X, y)
        s = scores(r, T)
        rec = dict(budget=B, q_top=float(s.max()) if len(s) else 0.0, q_perp=q_perp(r, T),
                   null=null_max(r, T, M_null, gen))
        grew = False
        # grow when the residual has structure (top share above every shuffle) that no candidate's span holds
        if arm == "full" and rec["q_perp"] > TAU and rec["q_top"] > max(rec["null"]) and net.layers[0].dout < H_max:
            add_hidden(net, gen); grew = True
            r, T, keys = tangents(net, X, y); s = scores(r, T)
        k = max(0, B - net.nparams())
        order = torch.argsort(s, descending=True)[:k].tolist()
        per_layer = {}
        for o in order:
            li, i, j, iv = keys[o]
            per_layer.setdefault(li, []).append((i, j, iv))
        for li, items in per_layer.items():
            net.layers[li].add(items)
        before = tr
        tr = train(net, X, y, steps, LR)
        if not math.isfinite(tr) or tr > 1.1 * before:
            events += 1
        rec.update(params=net.nparams(), train_mse=tr, test_rmse=rmse(net, Xt, yt), grew=grew,
                   width=net.layers[0].dout, added=len(order))
        stages.append(rec)
    return dict(stages=stages, collapse_events=events)


LR0, LR = 1e-2, 3e-3


def run_arm(task, arm, budgets, H=5, steps0=600, steps=300):
    torch.manual_seed(task["seed"])
    if arm in ("uniform", "quantile"):
        return run_spline(task, arm, budgets, H, steps0, steps)
    return run_hats(task, arm, budgets, H, steps0, steps)
