"""Pass 12983, parts 1, 2, 4: which family symmetries does parity allow, and do they give the quark pattern?
 (A) Anomalies.  U(1)_F on the 3221 theory with exact parity P (Q_i <-> Q^c_i-conjugate).  Two ways to combine them:
       commuting   ('vector'):  Q_i has charge q_i, the field Q^c_i (left-handed) has -q_i;
       inverting   ('axial'):   Q_i has q_i, Q^c_i has +q_i  - the usual Froggatt-Nielsen assignment.
     All anomaly coefficients are computed for every charge vector; heavy X, Xbar are vectorlike under both.
 (B) Texture of the commuting case: x_ia = c_ia eps^|q_i - q_a| (one flavon of charge 1, real vev in the gauge where its phase is removed, so parity is unbroken).  Diagonal entries are
     neutral: the symmetry protects MIXING, not masses.  Masses come from the partner masses M_a (free, as in all earlier fits).
     Prior-averaged probability of the 9 quark observables against the no-parity null, with MATCHED priors for mass ratios (steps log-uniform over 4 decades, as the null's Q + U steps).
     Averaged also over all charge vectors with q_i in 0..4, so that the choice of charges is paid for.
 (C) neutron EDM with a computed scalar two-loop function f_ab, and two bracketing shapes."""
import itertools, json, math, os, sys
from collections import Counter
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass12982_lowenergy.py"), encoding="utf-8").read().split("A_ = lambda *r:")[0]; G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; exec(src.replace("it < 45", "it < 24"), G)
core, obs, dev, estimate, m_null, P10, T = (G[k] for k in ("core", "obs", "dev", "estimate", "m_null", "P10", "T")); rng = G["rng"]; C = G["C"]
# (A)
def anomalies(q, l, s):
    """s = -1 commuting, +1 inverting; coefficients of SU3^2 F, SU2L^2 F, SU2R^2 F, BL^2 F, BL F^2, F^3, grav F"""
    f = [(x, F(1, 3), 3, "L") for x in q] + [(s * x, F(-1, 3), 3, "R") for x in q] + [(x, F(-1), 1, "L") for x in l] + [(s * x, F(1), 1, "R") for x in l]
    return dict(SU3=sum(2 * x for x, b, c, d in f if c == 3), SU2L=sum(c * x for x, b, c, d in f if d == "L"), SU2R=sum(c * x for x, b, c, d in f if d == "R"), BL2=sum(2 * c * b * b * x for x, b, c, d in f), BLF2=sum(2 * c * b * x * x for x, b, c, d in f), F3=sum(2 * c * x ** 3 for x, b, c, d in f), grav=sum(2 * c * x for x, b, c, d in f))
tab = {}
for s, n in ((-1, "commuting"), (1, "inverting")):
    c = Counter(); ok_ = 0; hier = 0; R = range(-3, 4); tot = 0
    for q in itertools.product(R, repeat=3):
        for l in itertools.combinations_with_replacement(R, 3):
            a = anomalies(q, l, s); tot += 1; bad = [k for k, v in a.items() if v]; c.update(bad)
            if not bad: ok_ += 1; hier += len(set(q)) == 3 and (s < 0 or min(q) >= 0)
    tab[n] = dict(charge_choices=tot, anomaly_free=ok_, anomaly_free_with_three_distinct_usable_quark_charges=hier, always_zero=[k for k in a if c[k] == 0]); print("(A)", n, tab[n])
res["anomalies"] = tab; assert tab["commuting"]["always_zero"] == ["SU3", "BL2", "F3", "grav"] or set(tab["commuting"]["always_zero"]) >= {"SU3", "BL2", "F3", "grav"}
w = anomalies((F(4, 3), F(1, 3), F(-5, 3)), (0, 0, 0), -1); assert not any(w.values()); res["solution"] = dict(quarks="(3,2,0) - 5/3 = (4/3, 1/3, -5/3)", leptons="(0,0,0)", anomalies={k: str(v) for k, v in w.items()}); print("    quark charges (3,2,0) minus their mean, leptons neutral: all anomalies", w)
# (B)
def m_vec(q):
    q = np.array(q, float); D = np.abs(q[:, None] - q[None, :])
    def m(h):
        """h: log eps, M3u, step, step, M3d, step, step"""
        n = len(h); e = P10(h[:, 0])[:, None, None] ** D[None]; sg = lambda: rng.choice([-1., 1.], (n, 3)); mass = lambda a: P10(np.stack([a[:, 0] + a[:, 1] + a[:, 2], a[:, 0] + a[:, 1], a[:, 0]], 1)) * sg()
        return C(n) * e, C(n) * e, mass(h[:, 1:4]), mass(h[:, 4:7])
    return m
lo = np.array([-2, -1, 0, 0, -1, 0, 0], float); hi = np.array([0, 2.5, 4, 4, 2.5, 4, 4], float)
def par_old(h):      # parity with inverting (shared-suppression) family factors, same matched mass priors: steps q (2), then masses as above
    n = len(h); q = G["st"](h[:, :2])[:, :, None]; sg = lambda: rng.choice([-1., 1.], (n, 3)); mass = lambda a: P10(np.stack([a[:, 0] + a[:, 1] + a[:, 2], a[:, 0] + a[:, 1], a[:, 0]], 1)) * sg(); return C(n) * q, C(n) * q, mass(h[:, 2:5]), mass(h[:, 5:8])
def m_cont(h):
    """continuous version: x_ia = c 10^-|y_i - y_a|, steps of y log-uniform over 2 decades each - exactly the null's prior for its Q factors"""
    n = len(h); y = np.stack([h[:, 0] + h[:, 1], h[:, 1], 0 * h[:, 0]], 1); e = P10(-np.abs(y[:, :, None] - y[:, None, :])); z = m_vec((0, 0, 0))(np.concatenate([np.zeros((n, 1)), h[:, 2:]], 1)); return C(n) * e, C(n) * e, z[2], z[3]
def m_mix(h):
    """robustness: partner masses also mix, M_ab ~ eps^|q_a - q_b| sqrt(M_a M_b); rotate the partners to the mass basis"""
    xu, xd, Mu, Md = m_vec((3, 2, 0))(h); D = np.abs(np.subtract.outer([3, 2, 0], [3, 2, 0])); e = P10(h[:, 0])[:, None, None] ** D; o = []
    for x, M in ((xu, Mu), (xd, Md)):
        r = C(len(h)); r = (r + r.conj().transpose(0, 2, 1)) / 2; A = r * e * np.sqrt(np.abs(M)[:, :, None] * np.abs(M)[:, None, :]); i = np.arange(3); A[:, i, i] = M; w_, U = np.linalg.eigh(A); k = np.argsort(-np.abs(w_), 1); w_ = np.take_along_axis(w_, k, 1); U = np.take_along_axis(U, k[:, None, :], 2); o.append((x @ U, w_))
    return o[0][0], o[1][0], o[0][1], o[1][1]
out = {}; lc, hc = np.r_[[0, 0], lo[1:]], np.r_[[2, 2], hi[1:]]; SV = [-.65, .1, 2.4, 2.8, 2., 1.7, 1.3]
Pn = estimate(m_null, np.full(8, -2.), np.zeros(8), "null: no parity, Q U D free", N=1200000); Po = estimate(par_old, np.r_[[-2, -2], lo[1:]], np.r_[[0, 0], hi[1:]], "parity, shared suppression (inverting)", N=1200000)
Pc = estimate(m_cont, lc, hc, "parity, commuting, continuous charges (prior matched to null)", N=1200000, seed=[.65, 1.3] + SV[1:]); Pv = estimate(m_vec((3, 2, 0)), lo, hi, "parity, commuting, charges (3,2,0)", N=1200000, seed=SV)
Pm = estimate(m_mix, lo, hi, "same, partner masses mixed as the symmetry allows", N=800000, seed=SV)
pq = {}
for q in [(a, b, 0) for a in range(5) for b in range(a + 1)]: pq[q] = (Pv if q == (3, 2, 0) else estimate(m_vec(q), lo, hi, f"commuting {q}", N=160000, seed=SV))[0]
avg = float(np.mean(list(pq.values()))); res["flavour"] = dict(null=Pn[:2], inverting=Po[:2], commuting_continuous=Pc[:2], commuting_320=Pv[:2], commuting_320_mixed_masses=Pm[:2], commuting_by_charge={str(k): v for k, v in pq.items()}, commuting_averaged_over_15_ordered_charges=avg)
res["bayes"] = dict(inverting_vs_null=Po[0] / Pn[0], commuting_continuous_vs_null=Pc[0] / Pn[0], mixed_masses_vs_null=Pm[0] / Pn[0], commuting_320_vs_null=Pv[0] / Pn[0], commuting_averaged_vs_null=avg / Pn[0]); print("(B) Bayes factors against no parity:", {k: f"{v:.2e}" for k, v in res["bayes"].items()}); print("    best charges:", sorted(pq.items(), key=lambda t: -t[1])[:6])
H, W = Pv[2], Pv[3]; W = W / W.sum(); res["posterior_320"] = dict(eps=[float(x) for x in P10(np.quantile(rng.choice(H[:, 0], 20000, p=W), [.16, .5, .84]))]); print("    posterior eps (16, 50, 84%):", res["posterior_320"]["eps"], "(Cabibbo 0.225)")
np.savez_compressed(os.path.join(ROOT, "data", "toe_pass12983_models.npz"), H=H[rng.choice(len(H), 60000, p=W)].astype(np.float32), Hc=Pc[2][rng.choice(len(Pc[2]), 60000, p=Pc[3] / Pc[3].sum())].astype(np.float32))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12983_selection.json"), "w"), indent=1, default=str)
