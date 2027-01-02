"""Pass 13208 E: superpartner loops as the source of the two missing masses.   at tree level the two cubics model has m_u = m_d = 0 and a good electron.
 gluino loop (Altmannshofer, Harnik, Zupan arXiv:1308.3653, eqs 41 and 44, light gluino):  L = alpha_s/(4 pi) 8/9 X,   X = (gluino/m)(mu/m),  m = scalar mass:
   up table    += L / tan b  D10 Y_u D10^T ,     down table += L tan b  D10 Y_d D5^T .     D10, D5: mixing tables of the scalars (in SU(5) one for the ten, one for the five), sizes d10, d5.
 two equations (m_u/m_t = 7e-6, m_d/m_b = 9e-4) fix d10 and d5 once X and tan b are given:   tan b^2 d5/d10 = 129.    tan b follows from the Higgs mass (two loop file of 13206).
 kaon: light gluino box, C4 = alpha_s^2 d10 d5/(9 m^2);  limits Re 3.6e-15, Im 1.1e-17 per GeV^2 (UTfit 2007).  all phases of order one unless noted."""
import json
import numpy as np
import toe_pass13206_twoloop as W
import toe_pass13206_source as S
C = S.C; AS = .065; L0 = AS / 4 / np.pi * 8 / 9; MU, MD = 7e-6, 9e-4
def row(m, r, mu):
    tb = W.tanb(m, max(r * m / 3, 1e3))
    if tb is None: return None
    L = L0 * r * mu; a = np.sqrt(MU * tb / L); b = MD / (L * tb * a); k = AS ** 2 * a * b / 9 / m ** 2; return dict(m=m, gluino=r, mu=mu, tanb=tb, d10=a, d5=b, kaon_re=k / 3.6e-15, kaon_im=k / 1.1e-17, ok=bool(a <= 1 and b <= 1 and k < 3.6e-15))
def draw(r, d): a = (r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3))) / 2 ** .5; return d * (a + a.conj().T) / 2 ** .5
def tables(U, D, q, r):
    L = L0 * q["gluino"] * q["mu"]; T, F = draw(r, q["d10"]), draw(r, q["d5"]); u = T @ U @ T.T; return U + L / q["tanb"] * u, D + L * q["tanb"] * T @ D @ F.T
def scan(U, D, E, q, n, seed=0):
    r = np.random.default_rng(seed); o = []
    for _ in range(n): u, d = tables(U, D, q, r); x = C.numbers(u, d, E); o.append([x[k] / S.TG[k] for k in S.R] + [abs(x["J"]) / C.JM])
    return np.array(o)
if __name__ == "__main__":
    R = [x for x in (row(m, r, mu) for m in (3e4, 1e5, 3e5, 1e6, 3e6, 1e7, 1e8) for r in (.01, .03, .1, .3) for mu in (1, 3, 10)) if x]; ok = [x for x in R if x["ok"]]; f = lambda x: {k: (v if isinstance(v, bool) else float("%.2g" % v)) for k, v in x.items()}
    print("allowed by sizes <= 1 and the real kaon limit:", len(ok), "of", len(R)); [print(f(x)) for x in ok]; print("closest others"); [print(f(x)) for x in sorted([x for x in R if not x["ok"]], key=lambda x: max(x["d5"], x["d10"], x["kaon_re"]))[:6]]
    U, D, E = S.base(); out = []; n = 1500
    for q in (ok or sorted(R, key=lambda x: max(x["d5"], x["d10"]))[:3])[:8]:
        p = scan(U, D, E, q, n); l = np.abs(np.log10(p + 1e-30)); K = S.R + ("J",); a = dict(**q, median=dict(zip(K, np.median(p, axis=0).tolist())), new4=float((l[:, [5, 6, 7, 8]].max(1) < .48).mean()), all9=float((l.max(1) < .48).mean())); out.append(a); print("m %.0e gluino %.2g mu %.2g" % (q["m"], q["gluino"], q["mu"]), {k: "%.2g" % v for k, v in a["median"].items()}, "new four within 3: %.3f all nine: %.3f" % (a["new4"], a["all9"]), flush=True)
    json.dump(dict(rows=R, draws=out), open("../data/toe_pass13208_loops.json", "w"), indent=1)
