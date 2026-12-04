r"""Pass 12796 (4): the gauge-invariant closed-loop amplitude for a general SU(3) colour holonomy.
A logical excitation carried around a closed loop with holonomy U returns as U.(state); its amplitude to return to the SAME code state is,
channel by channel, the product of the diagonal entries U_kk (or conj) of the colour components it carries:
    C_loop(U) = | sum_v amp_v prod_i U_{k_i k_i}^(*) |   (diagonal-product rule).
It is invariant under the code's residual gauge group N(T) = torus x| Weyl (torus conjugation leaves diag(U) fixed; Weyl conjugation permutes it),
and on the torus equals the Pass 12792 closed form |A0 + A1 tr U^2|.  Checks and evaluations:
(i) N(T) invariance on Haar-random U; (ii) Delta(27) elements; (iii) Haar-random SU(3) distribution; (iv) spin-1 rotations about an axis
perpendicular to the quantisation axis (disclination lines not aligned with the colour frame); (v) comparison with the Pass 12791 open-hop rule.
usage: py -3 analysis/explore_pass12796_loops.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12792_torus.py"), encoding="utf-8").read().split("zd = np.array")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12792_torus.py"), "__name__": "t"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
CJ, core, a, Sg, names = G["CJ_terms"], G["core"], G["a"], G["Sg"], G["names"]
Cloop = lambda U: float(abs(CJ(np.diag(U))))
rng = np.random.default_rng(11); w = np.exp(2j * np.pi / 3); out = {}
def haar(n=3):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2); q, r = np.linalg.qr(z); q = q @ np.diag(np.diag(r) / abs(np.diag(r)))
    return q / np.linalg.det(q) ** (1 / 3)
perms = [np.eye(3)[list(p)] for p in itertools.permutations(range(3))]
# (i) N(T) invariance
dev = 0.0
for _ in range(200):
    U = haar(); c0 = Cloop(U); ph = rng.uniform(0, 2 * np.pi, 2); D = np.diag(np.exp(1j * np.array([ph[0], ph[1], -ph.sum()])))
    dev = max(dev, abs(Cloop(D @ U @ D.conj().T) - c0))
    for P in perms: dev = max(dev, abs(Cloop(P @ U @ P.T) - c0))
out["NT_invariance_max_dev"] = dev
# torus agreement
out["torus_closed_form_max_dev"] = max(abs(Cloop(np.diag(np.exp(1j * np.array([p, q_, -p - q_])))) - abs(247 / 240 + 245 / 240 * np.sum(np.exp(2j * np.array([p, q_, -p - q_]))))) for p, q_ in rng.uniform(0, 2 * np.pi, (200, 2)))
# lepton-only part (channels with no coloured field) and quark-carrying neutral part
lep = sum(av for av, s_ in zip(a, Sg) if all(s_[i] == 0 or names[i] not in ("Q", "u^c", "d^c") for i in range(15)))
out["lepton_only_amplitude"] = float(lep); out["neutral_core"] = float(core)
# (ii) Delta(27)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w * w]); d27 = []
for a_, b_, c_ in itertools.product(range(3), repeat=3):
    U = (w ** a_) * np.linalg.matrix_power(X, b_) @ np.linalg.matrix_power(Z, c_); d27.append(dict(a=a_, b=b_, c=c_, C_loop=Cloop(U)))
out["delta27"] = d27
# (iii) Haar SU(3)
hs = np.array([Cloop(haar()) for _ in range(20000)])
out["haar"] = dict(mean=float(hs.mean()), median=float(np.median(hs)), min=float(hs.min()), frac_below_core=float((hs < core).mean()), frac_below_0p1=float((hs < 0.1).mean()))
# (iv) spin-1 rotations about x in the helicity basis (quantisation axis z)
Jx = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / np.sqrt(2); Jz = np.diag([1, 0, -1])
def rot(Jm, th):
    ev, V = np.linalg.eigh(Jm); return V @ np.diag(np.exp(-1j * th * ev)) @ V.conj().T
rows = []
for deg in (0, 30, 45, 60, 90, 120, 180):
    th = np.radians(deg); rows.append(dict(theta_deg=deg, about_z=Cloop(rot(Jz, th)), about_x=Cloop(rot(Jx, th))))
out["spin1_rotations"] = rows
for k, v in out.items():
    if k not in ("delta27",): print(k, v)
print("Delta(27):", sorted({(d["b"] != 0, round(d["C_loop"], 4)) for d in d27}))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12796_loops.json"), "w"), indent=1)
# (vi) annealed (fast-fluctuating) average over full SU(3) Haar vs torus Haar: |<sum_v amp_v prod U_kk>|
acc = 0j; N = 40000
for _ in range(N): acc += CJ(np.diag(haar()))
out["haar_SU3_annealed"] = float(abs(acc / N))
out["predicted_annealed_if_one_qqbar_pair"] = float(lep + (core - lep) / 3)
print("annealed SU(3) Haar:", out["haar_SU3_annealed"], " lep + (core-lep)/3 =", out["predicted_annealed_if_one_qqbar_pair"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12796_loops.json"), "w"), indent=1)
# (vii) thermometer redone for full SU(3): Haar x exp(h Re tr U), annealed closed-loop amplitude vs <P_3>
Us = [haar() for _ in range(60000)]; amps_ = np.array([CJ(np.diag(U)) for U in Us]); trs = np.array([np.trace(U) for U in Us])
th = []
for h in (0.0, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0):
    wgt = np.exp(h * trs.real); wgt /= wgt.sum()
    th.append(dict(h=h, P3=float((wgt * trs).sum().real / 3), C_ann=float(abs((wgt * amps_).sum()))))
out["SU3_thermometer"] = th
print("SU(3) thermometer:", [(r["h"], round(r["P3"], 3), round(r["C_ann"], 3)) for r in th])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12796_loops.json"), "w"), indent=1)
