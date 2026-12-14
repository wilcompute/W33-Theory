"""Pass 12971 controls: (a) is the massless-U(1)' anomaly cancellation a nontrivial check?  Recompute with a deliberately wrong
convention (antitriplet components' U(1)' charge sign flipped) and with random non-massless charge vectors.  (b) Y=0 doublet lifting:
for each pair of Y=0 doublet zero modes, is there an SM-singlet zero mode (1,1,0) making (1,2,20)(1,2,20)(1,1,35) neutral under T^2
weights and both massless U(1)'s?"""
import json, os, itertools
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12971_flag_alt_checks.json")))
Y = [F(x, 6) for x in (-2, -2, -2, 1, 1, 4)]; k = np.array([-2, -2, -2, 1, 1, 4])
ind_ = lambda w: w[0] * w[1] * (w[0] + w[1]) / 2
def comps_of(W):
    cs = []
    for a in range(6): cs.append(("32", (a,), Y[a], W[a], -ind_(W[a])))
    for a, b in itertools.combinations(range(6), 2): cs.append(("31", (a, b), Y[a] + Y[b], W[a] + W[b], -ind_(W[a] + W[b])))
    for S in itertools.combinations(range(6), 3):
        C = tuple(sorted(set(range(6)) - set(S)))
        if S < C: cs.append(("12", S, sum(Y[i] for i in S), sum(W[i] for i in S), -ind_(sum(W[i] for i in S))))
    for a, b in itertools.combinations(range(6), 2): cs.append(("11", (a, b), Y[a] - Y[b], W[a] - W[b], -ind_(W[a] - W[b])))
    return cs
dimC = {"32": 3, "31": 3, "12": 1, "11": 1}; dimL = {"32": 2, "31": 1, "12": 2, "11": 1}
def anomalies(cs, v, wrong=False):
    def q(c):
        if c[0] == "11": return v[c[1][0]] - v[c[1][1]]
        s = sum(v[i] for i in c[1]); return -s if (wrong and c[0] == "31") else s
    return [sum(c[4] * q(c) * 0.5 * dimL[c[0]] for c in cs if c[0] in ("32", "31")),
            sum(c[4] * q(c) * 0.5 * dimC[c[0]] for c in cs if c[0] in ("32", "12")),
            sum(c[4] * q(c) * float(c[2]) ** 2 * dimC[c[0]] * dimL[c[0]] for c in cs),
            sum(c[4] * q(c) * dimC[c[0]] * dimL[c[0]] for c in cs), sum(c[4] * q(c) ** 3 * dimC[c[0]] * dimL[c[0]] for c in cs)]
rng = np.random.default_rng(1); ctrl = dict(right=0, wrong=0, random_vector=0)
lift = []
for sol in D["solutions"]:
    W = np.array(sol["W"]); cs = comps_of(W)
    M = np.vstack([np.ones(6), k.astype(float), W[:, 0], W[:, 1]]); _, s_, vt = np.linalg.svd(M); V = vt[np.sum(s_ > 1e-9):]
    ctrl["right"] = max(ctrl["right"], max(abs(x) for v in V for x in anomalies(cs, v)))
    ctrl["wrong"] = max(ctrl["wrong"], max(abs(x) for v in V for x in anomalies(cs, v, wrong=True)))
    r = rng.normal(size=6); r -= r.mean(); r -= (r @ k) / (k @ k) * k  # orthogonal to 1 and Y only, not to fluxes
    ctrl["random_vector"] = max(ctrl["random_vector"], max(abs(x) for x in anomalies(cs, r)))
    # doublet lifting
    D0 = [c for c in cs if c[0] == "12" and c[2] == 0 and abs(c[4]) > 0]
    S0 = [c for c in cs if c[0] == "11" and c[2] == 0 and abs(c[4]) > 0]
    def vec(c, sign):  # (weight, U1' charges) of the left-handed field
        qv = [(v[c[1][0]] - v[c[1][1]]) if c[0] == "11" else sum(v[i] for i in c[1]) for v in V]
        return sign * np.concatenate([c[3], qv])
    lifted = 0; pairs = 0
    for d1, d2 in itertools.combinations_with_replacement(D0, 2):
        pairs += 1
        x = vec(d1, np.sign(d1[4])) + vec(d2, np.sign(d2[4]))
        if any(np.allclose(x + vec(s, np.sign(s[4])), 0, atol=1e-9) for s in S0): lifted += 1
    lift.append(dict(Y0_doublet_components=len(D0), pairs=pairs, pairs_with_renormalizable_singlet_mass=lifted))
res = dict(anomaly_max_correct=ctrl["right"], anomaly_max_wrong_sign_control=ctrl["wrong"], anomaly_max_random_vector_control=ctrl["random_vector"],
           doublet_lifting=lift, n_solutions_with_some_lifting=sum(l["pairs_with_renormalizable_singlet_mass"] > 0 for l in lift))
print({k_: v for k_, v in res.items() if k_ != "doublet_lifting"}); print(lift[:3])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12971_controls.json"), "w"), indent=1, default=str)
