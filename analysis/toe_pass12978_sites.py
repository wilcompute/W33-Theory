"""Pass 12978, part 1: the flavour pattern of 'one family per E8'.  If each E8 copy carries at most one split family (Pass 12977), family i sits at site i of a chain
1 - 2 - 3, and the Higgs doublets H_L, H_R live at one site (3).  Couplings cost one link factor per step: d = (s12 s23, s23, 1).  Parity holds at every site.
Variants: heavy partners X_a at every site (x_ia = d_i d_a c_ia) or all at the Higgs site (x_ia = d_i c_ia); common heavy masses mu_u, mu_d; one overall down
coupling g_d.  5 continuous parameters, 3150 random trials (as many as the null has charge choices).  Exact light states (model() of Pass 12977).
Prior art: flavour deconstruction 1712.01368, tri-hypercharge 2305.07690.  New input: the E8 family bound supplies the 'one family per site' assumption."""
import json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12977_flavour.py"), "__name__": "x"}; exec(open(G["__file__"], encoding="utf-8").read().split("rng = np.random.default_rng(5)")[0], G)
ok, obs, null, S1, S2, S3, cut, T = (G[k] for k in ("ok", "obs", "null", "S1", "S2", "S3", "cut", "T")); dag = lambda x: x.conj().transpose(0, 2, 1); t = lambda a: a.transpose(0, 2, 1)
def core(xu, xd, Mu, Md):
    uc, U = null(dag(xu), Mu); dc, D = null(dag(xd), Md); Q, Qp = null(t(xu), Mu); return t(Q) @ xu @ U + t(Qp) @ dag(xu) @ uc, t(Q) @ xd @ D
def every(S, s12, s23, mu, md, gd): d = np.array([s12 * s23, s23, 1.]); k = d[:, None] * d[None, :]; return core(S[0] * k, S[1] * k * gd, S[2] * mu, S[3] * md)
def higgs(S, s12, s23, mu, md, gd): d = np.array([s12 * s23, s23, 1.])[:, None]; return core(S[0] * d, S[1] * d * gd, S[2] * mu, S[3] * md)
def fnsite(S, s12, s23, gu, gd, _): d = np.array([s12 * s23, s23, 1.]); k = d[:, None] * d[None, :]; return S[0] * k, S[1] * k          # direct 4D Yukawas, no X
def lefty(S, s12, s23, a, b, _): d = np.array([s12 * s23, s23, 1.])[:, None]; r = np.array([a * b, a, 1.])[None, :]; return S[0] * d * r, S[1] * d   # parity-violating control: only left-handed fields deconstructed the same way
rng = np.random.default_rng(8); L = np.stack([10 ** rng.uniform(-2, 0, 3150), 10 ** rng.uniform(-2, 0, 3150), 10 ** rng.uniform(-2, 2, 3150), 10 ** rng.uniform(-2, 2, 3150), 10 ** rng.uniform(-2.5, 0, 3150)], 1)
for lab, f in (("X at every site", every), ("X at the Higgs site", higgs), ("no X: direct parity-symmetric Yukawas", fnsite), ("control: right-handed up hierarchy free, parity dropped", lefty)):
    P = L.copy();
    if f is lefty: P[:, 2:4] = 10 ** rng.uniform(-2, 0, (3150, 2))
    a = sorted(((ok(obs(*f(S1, *c))).mean(), i) for i, c in enumerate(P)), reverse=True)[:60]; b = sorted(((ok(obs(*f(cut(S2, 3000), *P[i]))).mean(), i) for _, i in a), reverse=True)[:10]
    i = max((ok(obs(*f(S2, *P[i]))).mean(), i) for _, i in b)[1]; o = obs(*f(S3, *P[i])); res[lab] = dict(P=float(ok(o).mean()), parameters=dict(zip(("s12", "s23", "p3", "p4", "p5"), P[i].round(4).tolist())), median_over_target=(np.median(o, 0) / T).round(2).tolist())
    print(lab, res[lab], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12978_sites.json"), "w"), indent=1)
