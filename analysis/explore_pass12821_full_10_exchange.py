r"""Pass 12821c -- does the mirror-family gap survive the FULL 10-exchange operator?
Parallel theorem (analysis/2026-12-09_toe_microscopic_dual_pair): H0 = -(Q + Q^dag), Q^dag = 1/2 sum_i P_i^2, unique Spin10
singlet ground E0 = -67.18866, first excitation Spin10 vector, gap 4.7679; all states outside the harmonic (vacuum) Spin12
module have |H0| < 62, and have c = C12 - C10 <= 133.
Integrating out a heavy REAL 10 coupled to (P_i + K_i) gives  -(1/2) sum_i (P_i + K_i)^2 = H0 - (1/2)(C12 - C10 - D^2)
(Casimir split C12 = C10 + D^2 + sum(P_i K_i + K_i P_i), parallel eq.).  Harmonic module: C12 = 144, Spin10 harmonic degree l
has C10 = l(l+8), ladder D = -(8-l), ..., 8-l (step 2), off-diagonal of Q^dag sqrt(f_l(k)), f_l(k) = k(9-l-k)(k+l+4)(13-k).
Check: reproduce E0 for H0 (validation), then the full operator; rigorous bound for all other modules:
    H_full >= -62 - (1/2)*133 = -128.5   (since -(1/2)(c - D^2) >= -c/2).
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def ladder(l, full):
    n = 9 - l
    H = np.zeros((n, n))
    for k in range(1, n):
        f = k * (9 - l - k) * (k + l + 4) * (13 - k)
        H[k - 1, k] = H[k, k - 1] = -np.sqrt(f)
    if full:
        Ds = np.arange(-(8 - l), 8 - l + 1, 2)
        H += np.diag(-0.5 * (144 - l * (l + 8) - Ds ** 2))
    return np.linalg.eigvalsh(H)
res = {}
for full in (False, True):
    rows = {l: [float(x) for x in ladder(l, full)[:2]] for l in range(9)}
    key = "full_10_exchange" if full else "H0_validation"
    lows = {l: v[0] for l, v in rows.items()}
    l_ground = min(lows, key=lows.get)
    srt = sorted(lows.values())
    res[key] = dict(lowest_by_l=lows, ground_l=int(l_ground), E_ground=srt[0], gap_to_next_l=srt[1] - srt[0])
res["H0_validation"]["matches_parallel_E0"] = abs(res["H0_validation"]["E_ground"] + 67.1886575) < 1e-5
res["bound_other_modules_full"] = -62 - 0.5 * 133
res["singlet_ground_rigorous_in_full"] = res["full_10_exchange"]["E_ground"] < res["bound_other_modules_full"]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12821_full_10_exchange.json"), "w"), indent=1)
