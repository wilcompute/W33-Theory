"""Pass 12979, part 3: the best any parity-symmetric model of this type can do.  All hyperparameters (family factors, column factors, heavy masses) are continuous and optimised;
the null gets the same treatment.  This removes the dependence on integer charges and on how many were tried.  Optimised on one sample, scored on a fresh one."""
import json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12978_sites.py"), "__name__": "x"}; exec(open(G["__file__"], encoding="utf-8").read().split("def every")[0], G)
obs, ok, core, T, sample = (G[k] for k in ("obs", "ok", "core", "T")), None, None, None, None
obs, ok, core, T = (G[k] for k in ("obs", "ok", "core", "T")); sample = G["G"]["sample"]
p10 = lambda a: 10. ** np.asarray(a)
def parity(S, x): q = np.array([x[0] + x[1], x[1], 0]); d = p10(q)[:, None]; return core(S[0] * d * p10(np.r_[x[2:4], 0])[None, :], S[1] * d * p10(x[4:7])[None, :], S[2] * p10(x[7:10]), S[3] * p10(x[10:13]))
def nullm(S, x): f = lambda a, b: p10(np.array([a + b, b, 0])); Q = f(x[0], x[1])[:, None]; return S[0] * Q * f(x[2], x[3]), S[1] * Q * f(x[4], x[5])
def broken(S, x): q, r = (np.array([x[i] + x[i + 1], x[i + 1], 0]) for i in (0, 2)); return S[0] * p10(q)[:, None] * p10(r)[None, :] * p10(x[4]), S[1] * p10(q)[:, None] * p10(np.array([x[5], x[6], 0]))[None, :]
def soft(o): d = np.maximum(np.abs(np.log10(np.maximum(o, 1e-30) / T)) - .4, 0); return np.exp(-(d ** 2).sum(-1) / .08).mean()
def run(f, n, lo, hi, seed):
    r = np.random.default_rng(seed); A = sample(100 + seed, 1500); X = r.uniform(lo, hi, (48, n)); V = np.array([soft(obs(*f(A, x))) for x in X])
    for it in range(90):                                                             # differential evolution, common random numbers
        for i in range(48):
            a, b, c = X[r.choice(48, 3, replace=False)]; best = X[V.argmax()]; base = best if r.random() < .5 else a; y = np.where(r.random(n) < .8, base + .6 * (b - c), X[i]); y = np.clip(y, lo, hi); v = soft(obs(*f(A, y)))
            if v > V[i]: X[i], V[i] = y, v
    return X[V.argmax()]
F_ = sample(77, 60000)
for lab, f, n, lo, hi in (("null, continuous charges", nullm, 6, -3., 0.), ("parity, all 13 hyperparameters free", parity, 13, np.array([-2.5] * 7 + [-3] * 6, float), np.array([0] * 7 + [4] * 6, float))):
    out = []
    for seed in (1, 2): x = run(f, n, lo, hi, seed); o = obs(*f(F_, x)); out.append((float(ok(o).mean()), x.round(2).tolist(), (np.median(o, 0) / T).round(2).tolist()))
    b = max(out); res[lab] = dict(P=b[0], both_seeds=[q[0] for q in out], hyper=b[1], median_over_target=b[2]); print(lab, res[lab], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12979_flavour_opt.json"), "w"), indent=1)
