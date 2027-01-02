"""Pass 13207 E: one source for everything.  a string effect has ONE absolute size e.  compared with the top it is e, compared with the bottom e / (y_b/y_t), compared with the tau e / (y_tau/y_t).
 y_b/y_t = (m_b/m_t at high energy, .0125) x tan(beta);  the Higgs mass wants tan(beta) 1.3 to 3.3 (toe_pass13206_twoloop.py).
 tree part: the real member of 13205 (m_u = m_d = V_td = J = 0).  twelve numbers compared."""
import json
import numpy as np
import toe_pass13206_complex as C
import toe_pass13206_source as S
TG = dict(C.ALL, db=9e-4, ut=7e-6); R = ("ct", "sb", "mutau", "etau", "btau", "Vcb", "Vub", "Vus", "Vtd", "db", "ut"); g = lambda r: (r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3))) / 2 ** .5
def scan(U, D, E, e, tb, n, seed=0):
    r = np.random.default_rng(seed); yb = .0125 * tb; el = np.linalg.svd(E, compute_uv=False)[0]; o = []          # D is in units of the bottom; E in units in which bottom/tau = b/tau of the member
    for _ in range(n): x = C.numbers(U + e * g(r), D + e / yb * g(r), E + e / yb * g(r)); o.append([x[k] / TG[k] for k in R] + [abs(x["J"]) / C.JM])
    return np.array(o)
if __name__ == "__main__":
    U, D, E = S.base(); import toe_pass13205_evolve as V
    t = C.tables(C.member(np.array(json.load(open("../data/toe_pass13205_evolve.json"))[0]["power"]), np.concatenate([json.load(open("../data/toe_pass13205_evolve.json"))[0]["dice"], np.zeros(400)]))); E = t["E"] / np.linalg.svd(t["D"], compute_uv=False)[0]; out = []; K = R + ("J",); new = [K.index(k) for k in ("db", "ut", "Vtd", "J")]
    for tb in (1.3, 1.7, 2.5, 3.3):
        for e in (0, 3e-6, 1e-5, 2e-5, 4e-5, 8e-5, 2e-4):
            q = scan(U, D, E, e, tb, 1500); L = np.abs(np.log10(q + 1e-30)); a = dict(tb=tb, e=e, T=float(-np.log(max(e, 1e-30)) / 2 / np.pi), median=dict(zip(K, np.median(q, axis=0).tolist())), new4=float((L[:, new].max(1) < .48).mean()), all12=float((L.max(1) < .48).mean()), all12_5=float((L.max(1) < .7).mean())); out.append(a); print("tanb", tb, "e %.0e" % e, "T %.2f" % a["T"], {k: "%.2g" % a["median"][k] for k in ("db", "ut", "Vtd", "J", "etau", "Vub", "Vus")}, "new four within 3: %.2f" % a["new4"], "all twelve within 3: %.2f, 5: %.2f" % (a["all12"], a["all12_5"]), flush=True)
    json.dump(out, open("../data/toe_pass13207_onesource.json", "w"), indent=1)
