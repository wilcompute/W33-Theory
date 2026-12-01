r"""Pass 12771 (2): where does a deconfined window open as the gauge-matter ratio K/J of the vertex code is tuned?
Unitary-gauge Z3 gauge-Higgs model on the 2x2 triangular torus (12 link qutrits, Pass 12770 builders), K = 1, J = 1/r.
For r in {3 (equal syndrome weights), 49/12 (SM code), 8, 16, 32, 64, 128, 256, 1036 (Golay g/D = 0.1)}: fidelity-susceptibility per link
along h (log grid) -> peak height and position; and the small-h lowest gap (= 12J, Pass 12770).  Also: which syndrome-weight patterns
(s1, s2, s3) of a weight-3 logical give a given K/J = 3 sum 1/s^2 / sum_{i<j} 1/(s_i s_j).
usage: py -3 analysis/explore_pass12771_kj.py"""
import json, math, os, itertools
import numpy as np
from fractions import Fraction
from scipy.sparse.linalg import eigsh, LinearOperator
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12770_round.py"), encoding="utf-8").read()
part = src.split("def torus22():")[1].split("geoms = {")[0]
G = dict(np=np, math=math, itertools=itertools, eigsh=eigsh, LinearOperator=LinearOperator)
exec("def torus22():" + part, G)
NL, F, seam = G["torus22"](); plaq, link = G["model"](NL, F, seam)
hs = np.exp(np.linspace(math.log(0.01), math.log(1.6), 17))
out = {"scan": {}}
for r in (3.0, 49 / 12, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 1035.72241183):
    J = 1.0 / r; vs = []; v0 = None
    for h in hs:
        e, v = G["ground"](plaq, link, NL, 1.0, J, float(h), v0); v0 = v; vs.append(v)
    chi = []
    for i in range(len(hs) - 1):
        ov = abs(float(vs[i] @ vs[i + 1])); dh = hs[i + 1] - hs[i]
        chi.append(2 * (1 - ov) / dh ** 2 / NL)
    i = int(np.argmax(chi)); hm = math.sqrt(hs[i] * hs[i + 1])
    out["scan"][f"{r:.4g}"] = dict(r=r, chi_per_link=chi, peak=chi[i], h_peak=hm, gap_small_h_12J=12 * J, edge=i in (0, len(chi) - 1))
    print(f"K/J = {r:8.3f}: chi_F/link peak {chi[i]:7.3f} at h/K = {hm:.3f}; small-h gap 12J = {12*J:.4f}K", flush=True)
# syndrome-weight patterns
N = 400; s1, s2, s3 = np.meshgrid(np.arange(1, 13), np.arange(1, N + 1), np.arange(1, N + 1), indexing="ij")
m = (s1 <= s2) & (s2 <= s3)
s1, s2, s3 = s1[m].astype(float), s2[m].astype(float), s3[m].astype(float)
kj = 3 * (1 / s1 ** 2 + 1 / s2 ** 2 + 1 / s3 ** 2) / (1 / (s1 * s2) + 1 / (s1 * s3) + 1 / (s2 * s3))
need = {}
for target in (8, 16, 32, 64, 128, 256):
    ok = np.where(kj >= target)[0]
    i = ok[np.argmin((s1 + s2 + s3)[ok])]
    need[str(target)] = dict(pattern=[int(s1[i]), int(s2[i]), int(s3[i])], KJ=float(kj[i]))
out["patterns_min_total_syndrome_weight"] = need
out["note"] = "K/J(1, n, n) = 3(n^2 + 2)/(2n + 1) ~ 3n/2: a large gauge-matter ratio needs one leg with a single syndrome bit and two legs each in ~2r/3 checks"
print("minimal syndrome-weight patterns:", need)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12771_kj.json"), "w"), indent=1, default=list)
