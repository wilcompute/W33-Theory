r"""Pass 12841b -- joint test of the two-torus instanton textures: the SAME two areas (A2, A3) must serve up quarks,
down quarks and charged leptons (each sector may use any full-rank placement pattern from pass 12841).
Predicted ratios m_i/m_3 = exp(-(p_i - p_3).A) up to O(1) coefficients; minimise the summed squared log error.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12841_twoflavon_instanton_connectivity.json")))
pats = [eval(k) for k in d["two_torus_instantons"]["patterns"]]
obsr = dict(up=(5e-6, 2.5e-3), down=(1.1e-3, 1.8e-2), lepton=(2.8e-4, 5.9e-2))
best = None; grid = np.linspace(0.2, 14, 140)
for A2 in grid:
    for A3 in grid:
        tot, choice = 0.0, {}
        for name, (r1, r2) in obsr.items():
            bb = None
            for p in pats:
                e = sorted(p[i][0] * A2 + p[i][1] * A3 for i in range(3))
                pr = (np.exp(-(e[2] - e[0])), np.exp(-(e[1] - e[0])))
                err = np.log(pr[0] / r1) ** 2 + np.log(pr[1] / r2) ** 2
                if bb is None or err < bb[0]: bb = (err, p, pr)
            tot += bb[0]; choice[name] = dict(pattern=str(bb[1]), pred=[float(v) for v in bb[2]])
        if best is None or tot < best[0]: best = (tot, A2, A3, choice)
tot, A2, A3, choice = best
out = dict(A2=float(A2), A3=float(A3), eps2=float(np.exp(-A2)), eps3=float(np.exp(-A3)), sum_sq_log_err=float(tot),
           rms_log10_err=float(np.sqrt(tot / 6) / np.log(10)), sectors=choice)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12841b_joint_areas.json"), "w"), indent=1)
# look-elsewhere: random 'observed' ratios, log-uniform r1 in [1e-6, 1e-2], r2 in [r1, 0.3]; best joint rms
rng = np.random.default_rng(1)
g2 = np.linspace(0.2, 14, 70)
P = np.array(pats, dtype=float)  # (npat, 3, 2)
def best_rms(obs):
    bestv = 1e9
    for A2 in g2:
        for A3 in g2:
            e = np.sort(P[:, :, 0] * A2 + P[:, :, 1] * A3, axis=1)
            l1 = -(e[:, 2] - e[:, 0]); l2 = -(e[:, 1] - e[:, 0])
            tot = sum(np.min((l1 - np.log(r1)) ** 2 + (l2 - np.log(r2)) ** 2) for r1, r2 in obs)
            bestv = min(bestv, tot)
    return np.sqrt(bestv / 6) / np.log(10)
real = best_rms(list(obsr.values()))
sims = []
for _ in range(200):
    obs = []
    for _ in range(3):
        r1 = 10 ** rng.uniform(-6, -2); r2 = 10 ** rng.uniform(np.log10(r1), np.log10(0.3)); obs.append((r1, r2))
    sims.append(best_rms(obs))
sims = np.array(sims)
out["look_elsewhere"] = dict(real_rms_coarse=float(real), random_median_rms=float(np.median(sims)),
                             p_value=float((sims <= real).mean()), n=len(sims))
print(out["look_elsewhere"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12841b_joint_areas.json"), "w"), indent=1)
