r"""Pass 12845b -- ground state of the kinetic-only ring Hamiltonian H = -t A_flip on the W(3,3) panel-model ground manifold
(balanced 2-factors; A_flip = adjacency of single alternating-apartment flips; diagonal self-energy constant through order 14,
parallel 49a687498).  Population Monte Carlo of the Perron vector psi (walkers ~ psi):  T = 1 + tau*A, a walker at x stays with
prob 1/(1+tau d(x)) or hops to a random flippable apartment, weight *= (1+tau d(x)); stochastic resampling.
Compare flippability d and cycle structure under psi with (i) uniform random walk on the flip graph (stationary ~ d) and
(ii) CP-SAT random 2-factors.  Crystal vs liquid: does psi concentrate on a few highly flippable states?
"""
import json, os, random, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
exec(open(os.path.join(HERE, "explore_pass12841c_dump_apartments.py")).read().split("with open")[0])
O = np.array(octs)                      # (1620, 8) edge indices in cyclic order
edge_octs = [[] for _ in range(160)]
for k, c in enumerate(octs):
    for e in c: edge_octs[e].append(k)
aff = [np.array(sorted({j for e in c for j in edge_octs[e]})) for c in octs]
def alt_mask(F, idx):
    s = F[O[idx]]                                    # (m, 8)
    ev, od = s[:, 0::2], s[:, 1::2]
    return (ev.all(1) & ~od.any(1)) | (od.all(1) & ~ev.any(1))
inc = [[fid[(p, l)] for l in range(40) if p in lines[l]] for p in range(40)] + [[fid[(p, l)] for p in sorted(lines[l])] for l in range(40)]
from ortools.sat.python import cp_model
def random_2factor(seed):
    m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in range(160)]
    for g in inc: m.Add(sum(x[e] for e in g) == 2)
    wv = np.random.default_rng(seed).integers(0, 1000, 160); m.Minimize(sum(int(wv[i]) * x[i] for i in range(160)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 10; s.parameters.random_seed = seed % 1000; s.Solve(m)
    return np.array([s.Value(v) for v in x], dtype=bool)
def cycles(F):
    adj = {}
    for e in np.nonzero(F)[0]:
        p, l = flags[e]; adj.setdefault(("p", p), []).append(("l", l)); adj.setdefault(("l", l), []).append(("p", p))
    seen, out = set(), []
    for v in adj:
        if v in seen: continue
        n, prev, cur = 0, None, v
        while True:
            seen.add(cur); n += 1
            nxt = [w for w in adj[cur] if w != prev][0] if prev is not None else adj[cur][0]
            prev, cur = cur, nxt
            if cur == v: break
        out.append(n)
    return tuple(sorted(out))
class Walker:
    def __init__(self, F):
        self.F = F.copy(); self.flip = alt_mask(self.F, np.arange(len(octs)))
    def deg(self): return int(self.flip.sum())
    def hop(self, rnd):
        k = rnd.choice(np.nonzero(self.flip)[0].tolist()); c = O[k]
        self.F[c] = ~self.F[c]; a = aff[k]; self.flip[a] = alt_mask(self.F, a)
rnd = random.Random(1); res = {}
starts = [random_2factor(9000 + i) for i in range(60)]
res["cpsat_degrees"] = dict(mean=float(np.mean([Walker(F).deg() for F in starts])), max=int(max(Walker(F).deg() for F in starts)))
# (i) plain random walk (stationary distribution ~ degree)
def random_walk(F, steps):
    w = Walker(F); ds = []
    for _ in range(steps): w.hop(rnd); ds.append(w.deg())
    return ds
rw = []
for F in starts[:10]: rw += random_walk(F, 3000)[1000:]
res["random_walk_degree"] = dict(mean=float(np.mean(rw)), p95=float(np.percentile(rw, 95)), max=int(max(rw)))
print("rw", res["random_walk_degree"], res["cpsat_degrees"], flush=True)
# (ii) population MC for psi
tau = 0.02; NW = 120; walkers = [Walker(starts[i % len(starts)]) for i in range(NW)]
logw_growth = []; deg_hist = []; t0 = time.time()
for step in range(4000):
    ws = np.empty(NW)
    for i, w in enumerate(walkers):
        d = w.deg()
        if rnd.random() > 1.0 / (1.0 + tau * d): w.hop(rnd)
        ws[i] = 1.0 + tau * d
    logw_growth.append(float(np.log(ws.mean())))
    # resample (systematic)
    cdf = np.cumsum(ws / ws.sum()); u = (rnd.random() + np.arange(NW)) / NW
    idx = np.searchsorted(cdf, u)
    new = []
    for j in idx:
        src = walkers[min(j, NW - 1)]; nw = Walker.__new__(Walker); nw.F = src.F.copy(); nw.flip = src.flip.copy(); new.append(nw)
    walkers = new
    if step >= 1500: deg_hist += [w.deg() for w in walkers]
    if step % 500 == 0: print(step, round(float(np.mean([w.deg() for w in walkers])), 1), round(time.time() - t0), flush=True)
lam = (np.exp(np.mean(logw_growth[1500:])) - 1) / tau
uniq = len({w.F.tobytes() for w in walkers})
# diversity: mean pairwise Hamming distance among final walkers
H = [int((walkers[i].F != walkers[j].F).sum()) for i in range(NW) for j in range(i + 1, NW)]
cyc = {}
for w in walkers: c = str(cycles(w.F)); cyc[c] = cyc.get(c, 0) + 1
res["perron_mc"] = dict(tau=tau, walkers=NW, lambda_max_estimate=float(lam), degree_mean=float(np.mean(deg_hist)), degree_p95=float(np.percentile(deg_hist, 95)),
                        degree_max=int(max(deg_hist)), distinct_final_states=uniq, mean_pairwise_hamming=float(np.mean(H)),
                        top_cycle_structures=dict(sorted(cyc.items(), key=lambda kv: -kv[1])[:5]))
print(json.dumps(res, indent=1), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12845b_flip_perron_dmc.json"), "w"), indent=1)
