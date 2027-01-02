"""Pass 13206 F: one tiny extra source.  the 13205 member has m_u = m_d = 0, V_td = 0, J = 0.  add to its up table a random complex table of size eu (top = 1) and to its down table one of size ed (bottom = 1).
 question: at which size do  m_d, m_u, V_td, J  come out right TOGETHER, while the eight old numbers stay?   the source is assumed here, not computed (natural candidate: strings wrapped on small curves, weight exp(-2 pi T))."""
import json
import numpy as np
import toe_pass13206_complex as C
TG = dict(C.ALL, db=9e-4, ut=7e-6); R = ("ct", "sb", "Vcb", "Vub", "Vus", "Vtd", "db", "ut")
def base(): b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; t = C.tables(C.member(np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)]))); return [t[k] / np.linalg.svd(t[k], compute_uv=False)[0] for k in "UD"] + [t["E"]]
def draw(r, rank):
    g = lambda *s: (r.normal(size=s) + 1j * r.normal(size=s)) / 2 ** .5
    return g(3, 3) if rank == 3 else np.outer(g(3), g(3))
def scan(U, D, E, eu, ed, n, rank, seed=0):
    r = np.random.default_rng(seed); o = []
    for _ in range(n): x = C.numbers(U + eu * draw(r, rank), D + ed * draw(r, rank), E); o.append([x[k] / TG[k] for k in R] + [abs(x["J"]) / C.JM])
    return np.array(o)
if __name__ == "__main__":
    U, D, E = base(); out = []; x0 = C.numbers(U, D, E); print("before", {k: "%.2g" % x0[k] for k in R + ("J",)})
    for rank in (3, 1):
        for ed in (0, 1e-4, 3e-4, 1e-3, 2e-3, 4e-3, 1e-2, 3e-2):
            q = scan(U, D, E, 1e-5, ed, 3000, rank); L = np.abs(np.log10(q + 1e-30)); new = [5, 6, 8]; a = dict(rank=rank, ed=ed, median=dict(zip(R + ("J",), np.median(q, axis=0).tolist())), new3=float((L[:, new].max(1) < .301).mean()), all9=float((L.max(1) < .48).mean())); out.append(a); print(rank, ed, {k: "%.2g" % v for k, v in a["median"].items()}, "Vtd, m_d, J within 2: %.3f" % a["new3"], "all nine within 3: %.3f" % a["all9"])
    for eu in (1e-6, 1e-5, 1e-4, 1e-3): q = scan(U, D, E, eu, 2e-3, 2000, 3); out.append(dict(eu=eu, ut=float(np.median(q[:, 7])))); print("eu", eu, "m_u/measured %.2g" % out[-1]["ut"], "Vub", "%.2g" % np.median(q[:, 3]), "Vtd %.2g" % np.median(q[:, 5]), "ct %.2g" % np.median(q[:, 0]))
    json.dump(out, open("../data/toe_pass13206_source.json", "w"), indent=1)
