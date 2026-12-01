r"""Pass 12777 (1)+(2): exact hopping coupling with all excursions, and the local 8+6 balanced code end to end.
Hopping error = the same single-site shift on both blocks of a link (X_i (x) X_i^dag), so each violated S_A check costs 2 Delta and the S_B
checks act as shifts: the two-block problem lives exactly on cosets F_3^n / rowspace(S_B) with energy 2 x #violated S_A checks; J_full(g)
from the momentum sectors of translation by the hopping logical.  This automatically sums every representative of the logical class, so it
is compared with both the per-representative C_J (Pass 12769 convention) and the class sum sum_reps C_J.  Codes: original SM, balanced
(r = c - a), local 8+6 (16 qutrits).  Ratio g_m/J (g_m from the Pass 12776 coset method) vs the crossover band 2.36-2.61.
usage: py -3 analysis/explore_pass12777_twoblock.py"""
import json, os, io, contextlib, time
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12776_vertex_exact.py"), encoding="utf-8").read().split("gs = [")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12776_vertex_exact.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
GX, r, c, nullspace_mod, rowspace, stats, amp, matter_levels = (G[k] for k in ("GX", "r", "c", "nullspace_mod", "rowspace", "stats", "amp", "matter_levels"))


def code_8p6():
    parts = [[1, 3, 6, 7, 10, 12, 13, 14], [2, 4, 5, 8, 9, 11]]; n = 16
    rows = [np.concatenate([g, [0]]) for g in GX]
    x = np.zeros(n, dtype=np.int64); x[parts[0]] = r[parts[0]]; x[15] = 1; rows.append(x)
    x = np.zeros(n, dtype=np.int64); x[parts[1]] = r[parts[1]]; x[15] = 2; rows.append(x)
    return np.array(rows) % 3, np.concatenate([c, [0]])


codes = {"original": (GX, c), "balanced": (np.vstack([GX, r]) % 3, c), "local_8p6": code_8p6()}
gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5]
res = {}
for name, (SA, cc) in codes.items():
    t0 = time.time(); SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    with contextlib.redirect_stdout(io.StringIO()):
        st = stats(SA, SB, name)
    dA, dB = st["dA"], st["dB"]
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    KB = nullspace_mod(SB % 3, 3) % 3; KA = nullspace_mod(SA % 3, 3) % 3
    vB = next(v for v in rowspace(KB) if (v != 0).sum() == dB and tuple(v) not in RA)
    repsA = [v for v in rowspace(KA) if (v != 0).sum() == dA and tuple(v) not in RB]
    vA = repsA[0]
    classA = [v for v in repsA if int(vB @ v) % 3 == int(vB @ vA) % 3]
    CJ_rep = sorted({float(amp(v, SA, scale=2)) for v in repsA}); CJ_class = float(sum(amp(v, SA, scale=2) for v in classA))
    Cm = float(Fraction(st["C_m"]))
    _, lm = matter_levels(SA, SB, gs, vB)
    gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
    _, lj = matter_levels(SB, SA, [g / 2 for g in gs], vA)       # energies 2 x violations: H = 2 (viol - (g/2) S)
    J = 2 * (0.5 * (lj[:, 1] + lj[:, 2]) - lj[:, 0]) / 3
    rows = []
    for k, g in enumerate(gs):
        rows.append(dict(g=g, g_m=float(gm[k]), J_full=float(J[k]), J_class_pert=CJ_class * g ** dA, ratio_full=float(gm[k] / J[k]),
                         ratio_pert_class=Cm * g ** dB / (CJ_class * g ** dA)))
    def cross(key, tgt):
        y = np.array([x[key] for x in rows])
        for k in range(len(gs) - 1):
            if (y[k] - tgt) * (y[k + 1] - tgt) <= 0:
                return float(gs[k] + (gs[k + 1] - gs[k]) * (np.log(tgt) - np.log(y[k])) / (np.log(y[k + 1]) - np.log(y[k])))
        return None
    res[name] = dict(n=int(SA.shape[1]), dA=dA, dB=dB, C_m=Cm, C_J_per_rep=CJ_rep, n_reps_class=len(classA), C_J_class=CJ_class, rows=rows,
                     min_ratio_full=float(min(x["ratio_full"] for x in rows)), max_ratio_full=float(max(x["ratio_full"] for x in rows)),
                     crossing_full=[cross("ratio_full", 2.36), cross("ratio_full", 2.61)],
                     crossing_pert_class=[cross("ratio_pert_class", 2.36), cross("ratio_pert_class", 2.61)])
    print(f"{name}: n={SA.shape[1]} (dA,dB)=({dA},{dB}) C_m {Cm:.3f}; C_J per rep {CJ_rep[0]:.4f}-{CJ_rep[-1]:.4f}, class sum over {len(classA)} reps {CJ_class:.3f} ({time.time()-t0:.0f}s)", flush=True)
    for x in rows:
        print(f"   g/D={x['g']}: J_full/J_class_pert {x['J_full']/x['J_class_pert']:.3f}, g_m/J full {x['ratio_full']:.3f}, pert(class) {x['ratio_pert_class']:.3f}", flush=True)
    print(f"   crossing of 2.36-2.61: full {res[name]['crossing_full']}, pert(class) {res[name]['crossing_pert_class']}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12777_twoblock.json"), "w"), indent=1)
