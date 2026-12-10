"""POST-HOC: pre-registered SGD lr 0.05 diverged (nan) on all seeds. Rerun SGD at lr 0.005 for completeness."""
import torch, e3_nn_lib as L
for seed in range(3):
    r = {k: None for k in (1, 25, 250)}
    for k in r:
        import torch.optim
        orig = torch.optim.SGD
        r[k] = L.run(seed, "sgd_low", k)
    print(seed, {k: round(v, 6) for k, v in r.items()}, "interleaved best" if r[1] < min(r[25], r[250]) else "blocked best", flush=True)
