"""Stage 0 #7 E3: blocked vs interleaved training of a small MLP on two realizable sources, SGD vs heavy-ball momentum."""
import torch, json, sys
torch.set_num_threads(4)
def mlp(h=64): return torch.nn.Sequential(torch.nn.Linear(2, h), torch.nn.Tanh(), torch.nn.Linear(h, h), torch.nn.Tanh(), torch.nn.Linear(h, 1))
def run(seed, opt_name, sched_k, steps=6000, bs=32):
    g = torch.Generator().manual_seed(1000 + seed); torch.manual_seed(seed)
    teacher = torch.nn.Sequential(torch.nn.Linear(2, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1))
    with torch.no_grad():
        for p in teacher.parameters(): p.copy_(torch.randn(p.shape, generator=g) * 1.5)
    muA, muB = torch.tensor([-1.5, 0.]), torch.tensor([1.5, .5])
    def sample(mu, n): return mu + .6 * torch.randn(n, 2, generator=g)
    testA, testB = sample(muA, 2000), sample(muB, 2000)
    with torch.no_grad(): yA, yB = teacher(testA), teacher(testB)
    torch.manual_seed(seed + 7); net = mlp()
    opt = torch.optim.SGD(net.parameters(), lr=0.05) if opt_name == "sgd" else torch.optim.SGD(net.parameters(), lr=0.005) if opt_name == "sgd_low" else torch.optim.SGD(net.parameters(), lr=0.005, momentum=0.9)
    hist = []
    for t in range(steps):
        src = (t % 2) if sched_k == 1 else ((t // sched_k) % 2)
        x = sample(muA if src == 0 else muB, bs)
        with torch.no_grad(): y = teacher(x)
        loss = ((net(x) - y) ** 2).mean(); opt.zero_grad(); loss.backward(); opt.step()
        if t >= steps - 500:
            with torch.no_grad(): hist.append(0.5 * (((net(testA) - yA) ** 2).mean() + ((net(testB) - yB) ** 2).mean()).item())
    return sum(hist) / len(hist)
