"""Pass 12971 (Claude track): consistency of the 24 alternative-hypercharge flag solutions (Pass 12970).
(1) Anomaly class: SU(6) in E8 has embedding index 1 (sum of Dynkin indices over 248 = 6+6+12+6 = 30), so the E8 instanton class is
    c2(V) = -1/2 sum c1(L_a)^2; with c2(TX) = 0 (nearly-Kahler) and trivial hidden bundle the five-brane class is W = -c2(V), paired
    with (w1, w2) via int w1^2 w2 = int w1 w2^2 = 1, int w1^3 = int w2^3 = 0 (Pass 12966).
(2) Massless extra U(1)' anomalies (must vanish from the spectrum: a massless U(1) has no Green-Schwarz coupling) - a check of the
    bookkeeping: U(1)'-SU(3)^2, U(1)'-SU(2)^2, U(1)'-U(1)_Y^2, U(1)'-grav, U(1)'^3 (both U(1)'s).
(3) Higgs and top: line-bundle cohomology on G/T sits in ONE degree (BWB), so each component's zero modes have one chirality.
    H_u = left-handed (1,2,+1/2); top operator Q_a u^c_{bc} H_u{def} with {a},{b,c},{d,e,f} a partition of {0..5}.
(4) U(1)' breaking singlets (1,1,0) with zero modes; Y=0 doublet mass terms (1,2,20)(1,2,20)(1,1,35) charge-allowed."""
import json, os, itertools
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
near = json.load(open(os.path.join(ROOT, "data", "toe_pass12970_alt_near.json")))
sols = near["examples"]
# load all 24 by recomputing quickly (examples saved only 5): rerun selection
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass12970_alt_hypercharge.py"), encoding="utf-8").read()
exec(src.split("box = [")[0])
Y = [F(x, 6) for x in (-2, -2, -2, 1, 1, 4)]; k = np.array([-2, -2, -2, 1, 1, 4])
vals = np.array(list(itertools.product(range(-2, 3), repeat=2))); idx = np.array(list(itertools.product(range(25), repeat=5)))
P = vals[idx][:, :, 0]; Qq = vals[idx][:, :, 1]; p6 = -P.sum(1); q6 = -Qq.sum(1)
keep = ((k[:5] * P).sum(1) + k[5] * p6 == 0) & ((k[:5] * Qq).sum(1) + k[5] * q6 == 0)
allsols = []
for row in idx[keep]:
    W = [vals[r].astype(float) for r in row]; W.append(-sum(W, np.zeros(2)))
    n = spectrum(Y, W)
    if all(abs(n.get(kk, 0) - 3) < 1e-9 for kk in SM) and all(abs(v) < 1e-9 for kk, v in n.items() if kk not in SM and kk != ("12", F(0))):
        allsols.append(np.array(W))
print("solutions:", len(allsols))
top = {(1, 1, 1): 0, (2, 2, 2): 0, (1, 1, 2): 1, (1, 2, 2): 1}
def T(a, b, c): return top[tuple(sorted((a, b, c)))]
def five_brane(W):
    # c2(V) = -1/2 sum c1^2 ; c1 = p w1 + q w2 ; W5 = -c2 = 1/2 sum (p w1 + q w2)^2 -> pair with w1, w2
    pair = []
    for i in (1, 2):
        s = 0
        for p, q in W:
            s += 0.5 * (p * p * T(1, 1, i) + 2 * p * q * T(1, 2, i) + q * q * T(2, 2, i))
        pair.append(s)
    return pair
ind_ = lambda w: w[0] * w[1] * (w[0] + w[1]) / 2
out = []
for W in allsols:
    M = np.vstack([np.ones(6), k.astype(float), W[:, 0], W[:, 1]])
    _, s_, vt = np.linalg.svd(M); V = vt[np.sum(s_ > 1e-9):]          # massless U(1)' charge vectors (2 x 6)
    # chiral components: (rep, indices, Y, weight, n_left)
    comps = []
    for a in range(6): comps.append(("32", (a,), Y[a], W[a], -ind_(W[a])))
    for a, b in itertools.combinations(range(6), 2): comps.append(("31", (a, b), Y[a] + Y[b], W[a] + W[b], -ind_(W[a] + W[b])))
    for S in itertools.combinations(range(6), 3):
        C = tuple(sorted(set(range(6)) - set(S)))
        if S < C: comps.append(("12", S, sum(Y[i] for i in S), sum(W[i] for i in S), -ind_(sum(W[i] for i in S))))
    for a, b in itertools.permutations(range(6), 2):
        if a < b: comps.append(("11", (a, b), Y[a] - Y[b], W[a] - W[b], -ind_(W[a] - W[b])))
    # for 3bar (rep "31") the field is the antitriplet with Y as listed; components with negative n are conjugates: (R, Y, q, n) -> (Rbar, -Y, -q, -n)
    def charge(c, v): return sum(v[i] for i in c[1]) if c[0] != "11" else v[c[1][0]] - v[c[1][1]]
    dimC = {"32": 3, "31": 3, "12": 1, "11": 1}; dimL = {"32": 2, "31": 1, "12": 2, "11": 1}
    an = {}
    for j, v in enumerate(V):
        A3 = sum(c[4] * charge(c, v) * 0.5 * dimL[c[0]] for c in comps if c[0] in ("32", "31"))
        A2 = sum(c[4] * charge(c, v) * 0.5 * dimC[c[0]] for c in comps if c[0] in ("32", "12"))
        AY = sum(c[4] * charge(c, v) * float(c[2]) ** 2 * dimC[c[0]] * dimL[c[0]] for c in comps)
        Ag = sum(c[4] * charge(c, v) * dimC[c[0]] * dimL[c[0]] for c in comps)
        A333 = sum(c[4] * charge(c, v) ** 3 * dimC[c[0]] * dimL[c[0]] for c in comps)
        an[f"U1'_{j}"] = dict(SU3=A3, SU2=A2, YY=AY, grav=Ag, cubic=A333)
    # Higgs: (1,2) components with Y = -1/2 representative; n>0 -> L/H_d left-handed; n<0 -> left-handed H_u in complement
    Hu = [(c[1], -c[4]) for c in comps if c[0] == "12" and c[2] == F(-1, 2) and c[4] < 0]
    Ld = [(c[1], c[4]) for c in comps if c[0] == "12" and c[2] == F(-1, 2) and c[4] > 0]
    Qs = [c[1][0] for c in comps if c[0] == "32" and c[2] == F(1, 6) and c[4] > 0]
    Us = [c[1] for c in comps if c[0] == "31" and c[2] == F(-2, 3) and c[4] > 0]
    HuSets = [tuple(sorted(set(range(6)) - set(S))) for S, _ in Hu]
    topops = [(a, bc, d) for a in Qs for bc in Us for d in HuSets if sorted((a,) + bc + d) == list(range(6))]
    sing = [(c[1], c[4], [charge(c, v) for v in V]) for c in comps if c[0] == "11" and c[2] == 0 and abs(c[4]) > 0]
    out.append(dict(W=W.tolist(), five_brane_pairing=five_brane(W), anomalies=an, n_Hu=sum(x for _, x in Hu), n_L_plus_Hd=sum(x for _, x in Ld),
                    top_operators=[[a, list(bc), list(d)] for a, bc, d in topops], n_U1_breaking_singlets=len(sing)))
fb = [o["five_brane_pairing"] for o in out]
maxan = max(abs(x) for o in out for a in o["anomalies"].values() for x in a.values())
res = dict(n=len(out), five_brane_effective_all=all(min(p) >= 0 for p in fb), five_brane_pairings=sorted(set(tuple(p) for p in fb)),
           max_massless_U1_anomaly=maxan, n_with_Hu=sum(o["n_Hu"] > 0 for o in out), n_with_top_operator=sum(len(o["top_operators"]) > 0 for o in out),
           Hu_counts=sorted(set(o["n_Hu"] for o in out)), n_with_singlets=sum(o["n_U1_breaking_singlets"] > 0 for o in out), solutions=out)
print({k_: v for k_, v in res.items() if k_ != "solutions"})
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12971_flag_alt_checks.json"), "w"), indent=1, default=str)
