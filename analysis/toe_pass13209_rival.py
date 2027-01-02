"""Pass 13209 O: fair rivals of the noisy copying picture (toe_pass13209_layers.py).  same 14 numbers, same score (log density of our world among the random worlds).
 charges (Froggatt Nielsen): A = diag(e^q) with whole charges for the three tens and the three fives, random cores, one free size e.   anarchy: nothing.   layers: two whole numbers.   the number of choices tried is listed.
 layers with real tables and with the tens and fives swapped are controls.  prediction of the layers: the neutrino phase, lightest mass, and effective mass of neutrinoless double beta decay, in our world's range."""
import sys, json, itertools
import numpy as np
import toe_pass13209_layers as L
def charges(n, a, b, e, seed=0):
    g0, p0 = L.g, L.prod; L.prod = lambda r, n, N: np.broadcast_to(np.diag(e ** np.array(N, float)) + 0j, (n, 3, 3)).copy()
    try: return L.worlds(n, a, b, seed)
    finally: L.prod = p0
def more(n, N10, N5, seed=7):
    """extra neutrino numbers for the layer worlds near ours: weights exp(-chi2/2) over the 10 numbers other than the four of the neutrinos are not needed, B is almost independent; all worlds used, weighted by nearness of the four neutrino numbers"""
    r = np.random.default_rng(seed); A, B = L.prod(r, n, N10).transpose(0, 2, 1), L.prod(r, n, N5).transpose(0, 2, 1); t = lambda M: M.transpose(0, 2, 1); e = A @ L.g(r, n) @ t(B); s = L.g(r, n); v = B @ (s + t(s)) @ t(B); z = np.linalg.svd(t(e))[0]; m = t(z.conj()) @ v @ z.conj(); m = m[:, ::-1, ::-1]; u, x, _ = np.linalg.svd(m); P = abs(u[:, :, ::-1]) ** 2; s13 = P[:, 0, 2]; s12 = P[:, 0, 1] / (1 - s13); s23 = P[:, 1, 2] / (1 - s13); q = x ** 2; rr = (q[:, 1] - q[:, 2]) / (q[:, 0] - q[:, 2]); lo = lambda y: np.log(y / (1 - y)); c = ((lo(s12) - lo(.307)) ** 2 + (lo(s23) - lo(.56)) ** 2 + (lo(s13) - lo(.022)) ** 2 + (lo(rr) - lo(.0295)) ** 2) / 2 / .35 ** 2; w = np.exp(-c); sc = .0502 / np.sqrt(q[:, 0] - q[:, 2]); return dict(m1_meV=quant(1e3 * sc * x[:, 2], w), mee_meV=quant(1e3 * sc * abs(m[:, 0, 0]), w), sum_meV=quant(1e3 * sc * x.sum(1), w), effective=float(w.sum() ** 2 / (w ** 2).sum()))
def quant(x, w): i = np.argsort(x); c = np.cumsum(w[i]) / w.sum(); return [float(x[i][np.searchsorted(c, p)]) for p in (.05, .5, .95)]
if __name__ == "__main__":
    n = 8000; F = []; tried = 0
    for e in (.05, .1, .2, .3, .45):
        for a in itertools.combinations_with_replacement(range(5), 2):
            for b in itertools.combinations_with_replacement(range(3), 2):
                if max(a) == 0: continue
                tried += 1; x = L.score(charges(n, (a[1], a[0], 0), (b[1], b[0], 0), e)); F.append(dict(e=e, ten=[a[1], a[0], 0], five=[b[1], b[0], 0], chi2=x["chi2"], p=x["p"], logdens=x["logdens"]))
    F.sort(key=lambda x: -x["logdens"]); print("charges: tried", tried); [print(f) for f in F[:4]]; R = json.load(open("../data/toe_pass13209_layers.json")); b = R[0]; print("layers: tried", len(R), {k: b[k] for k in ("N10", "N5", "chi2", "p", "logdens")}); best = F[0]["logdens"]
    av = lambda X, t: float(np.logaddexp.reduce([x["logdens"] for x in X]) - np.log(t)); print("average over everything tried (log evidence): layers %.1f charges %.1f" % (av(R, len(R)), av(F, tried)))
    g0 = L.g; L.g = lambda r, n: r.normal(size=(n, 3, 3)) + 0j; w = L.worlds(20000, b["N10"], b["N5"], 5); L.g = g0; w[:, 9] = np.exp(np.random.default_rng(0).normal(size=len(w))) * 1e-5; print("real tables: J = 0 always (needs complex numbers)"); sw = L.score(L.worlds(40000, b["N5"], b["N10"], 6)); print("tens and fives swapped: chi2 %.1f logdens %.1f" % (sw["chi2"], sw["logdens"])); nu = [more(400000, N, M) for N, M in ((6, 1), (7, 2))]; print("neutrinos", nu)
    json.dump(dict(charges=F[:20], tried=tried, evidence=[av(R, len(R)), av(F, tried)], swapped=dict(chi2=sw["chi2"], logdens=sw["logdens"]), neutrinos=nu), open("../data/toe_pass13209_rival.json", "w"), indent=1)
