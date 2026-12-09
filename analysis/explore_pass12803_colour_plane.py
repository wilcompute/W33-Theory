r"""Pass 12803: the colour link on the incidence graph of p^perp = PG(2,3), and the resulting predictions at M_Z.
Fix a W33 point p.  p^perp is a projective plane PG(2,3) (13 points); its point-line incidence graph has 26 vertices, is 4-regular bipartite,
spectrum +-4, +-sqrt(3) (Laplacian gap 4 - sqrt 3).  Proposal: the SU(3) link is the 26-carrier Lambda^3(C^6) ferromagnet on this graph
(n_3 = 26: 1/alpha_3 = 45.31), the SU(2) link the 27-carrier SO(5)-vector ferromagnet on AG(3,3) (n_2 = 27: 1/alpha_2 = 44.71), the U(1) link
the 40-carrier spin-one rotor (1/alpha_Y = 62.83).  Two-loop SM running from mu_* (fixed by alpha_Y) down to M_Z.
usage: py -3 analysis/explore_pass12803_colour_plane.py"""
import itertools, json, os, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("tl", os.path.join(HERE, "explore_pass12802_twoloop.py"))
# reuse the RGE machinery without re-running its main body: copy the needed pieces
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s0 = 0.1180; yt0 = 0.99
a1 = 5 / 3 * a_em / (1 - s2); a2 = a_em / s2
b = np.array([41 / 10, -19 / 6, -7.0]); B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]); dY = np.array([17 / 10, 3 / 2, 2.0])
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def rhs(t, y):
    a = y[:3]; yt = y[3]; g1s, g2s, g3s = 4 * np.pi * a
    da = b / (2 * np.pi) * a ** 2 + a ** 2 / (8 * np.pi ** 2) * (B @ a) - dY * a ** 2 * yt ** 2 / (32 * np.pi ** 3)
    return np.concatenate([da, [yt / (16 * np.pi ** 2) * (4.5 * yt ** 2 - 8 * g3s - 2.25 * g2s - 0.85 * g1s)]])
up = solve_ivp(rhs, [0, np.log(1.22e19 / MZ)], [a1, a2, a_s0, yt0], rtol=1e-10, atol=1e-13, dense_output=True)
target = 2 * np.pi * 40 / 4
tst = brentq(lambda t: 5 / 3 / up.sol(t)[0] - target, 20, 39); yts = up.sol(tst)[3]
inv2 = np.pi / 2 * np.sqrt(27 * 30); inv3 = 4 * np.pi / (4 * np.sqrt(3 / (0.75 * 26 ** 2 + 4.5 * 26)))
dn = solve_ivp(rhs, [tst, 0], [5 / 3 / target, 1 / inv2, 1 / inv3, yts], rtol=1e-10, atol=1e-13)
aM = dn.y[:3, -1]; iY = 5 / 3 / aM[0]; i2 = 1 / aM[1]
pred = dict(sin2thetaW=float(i2 / (iY + i2)), alpha_s=float(aM[2]), inv_alpha_em=float(iY + i2))
# PG(2,3) incidence graph
pts = []
for v in itertools.product(range(3), repeat=3):
    if any(v):
        f = next(x for x in v if x); v = tuple((x * (1 if f == 1 else 2)) % 3 for x in v)
        if v not in pts: pts.append(v)
lines = pts[:]                                   # dual coordinates
inc = np.array([[1 if sum(p[i] * l[i] for i in range(3)) % 3 == 0 else 0 for l in lines] for p in pts])
Adj = np.block([[np.zeros((13, 13)), inc], [inc.T, np.zeros((13, 13))]])
ev = np.round(np.linalg.eigvalsh(Adj), 6); vals, cnt = np.unique(ev, return_counts=True)
Lap = np.diag(Adj.sum(1)) - Adj; lam2 = float(np.sort(np.linalg.eigvalsh(Lap))[1])
out = dict(log10_mu_star=float(np.log10(MZ * np.exp(tst))), inv_alpha2_link=float(inv2), inv_alpha3_link=float(inv3), prediction=pred,
           measured=dict(sin2thetaW=0.23122, alpha_s=0.1180, inv_alpha_em=127.951),
           incidence_graph=dict(n_vertices=26, degree=sorted(set(Adj.sum(1).astype(int).tolist())), spectrum={str(v): int(c) for v, c in zip(vals, cnt)}, laplacian_gap=lam2,
                                gap_pred=4 - np.sqrt(3)))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12803_colour_plane.json"), "w"), indent=1)
print("mu_* = 10^%.3f GeV; links: 1/a2 = %.2f (27), 1/a3 = %.2f (26)" % (out["log10_mu_star"], inv2, inv3))
print("prediction at M_Z: sin2thetaW %.4f (0.23122)  alpha_s %.4f (0.1180)  1/alpha_em %.2f (127.95)" % (pred["sin2thetaW"], pred["alpha_s"], pred["inv_alpha_em"]))
print("PG(2,3) incidence graph:", out["incidence_graph"])
