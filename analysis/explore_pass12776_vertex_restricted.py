r"""Pass 12776 (3b): like-for-like control for the exact vertex couplings.  J(g) was computed with errors only on the support of one hopping
logical; here g_m(g) is recomputed the same way (errors only on the support of one minimal B-logical, penalty Delta per violated SB check),
so the enhancement over perturbation theory splits into (a) repeated-site paths on the support and (b) excursions onto other sites.
usage: py -3 analysis/explore_pass12776_vertex_restricted.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12776_vertex_exact.py"), encoding="utf-8").read().split("gs = [")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12776_vertex_exact.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
GX, r, c, nullspace_mod, rowspace, stats = (G[k] for k in ("GX", "r", "c", "nullspace_mod", "rowspace", "stats"))
from fractions import Fraction
FULL = json.load(open(os.path.join(ROOT, "data", "explore_pass12776_vertex_exact.json")))


def restricted(rep, checks, gs, scale):
    sup = list(np.nonzero(rep)[0]); st = list(itertools.product(range(3), repeat=len(sup))); ix = {s: i for i, s in enumerate(st)}
    E = np.zeros(len(st)); H1 = np.zeros((len(st), len(st)))
    for s in st:
        e = np.zeros(checks.shape[1], dtype=np.int64); e[sup] = s; E[ix[s]] = scale * ((checks @ e) % 3 != 0).sum()
        for k in range(len(sup)):
            for d in (1, 2):
                t = list(s); t[k] = (t[k] + d) % 3; H1[ix[s], ix[tuple(t)]] += 1
    T = np.zeros_like(H1)
    for s in st:
        t = tuple((np.array(s) + rep[sup]) % 3); T[ix[t], ix[s]] = 1
    w3 = np.exp(2j * np.pi / 3); out = []
    for g in gs:
        H = np.diag(E) - g * H1; lv = []
        for q in range(3):
            P = (np.eye(len(st)) + w3 ** (-q) * T + w3 ** (-2 * q) * T @ T) / 3
            ev = np.linalg.eigvalsh(P.conj().T @ H @ P + 50 * (np.eye(len(st)) - P)); lv.append(ev[0])
        out.append((0.5 * (lv[1] + lv[2]) - lv[0]) / 3)
    return np.array(out)


res = {}
for name, SA in (("balanced", np.vstack([GX, r]) % 3), ("original", GX)):
    SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
    with contextlib.redirect_stdout(io.StringIO()):
        st = stats(SA, SB, name)
    dB = st["dB"]; RA = {tuple(x) for x in rowspace(SA)}; KB = nullspace_mod(SB % 3, 3) % 3
    LA = None
    repsB = [v for v in rowspace(KB) if (v != 0).sum() == dB and tuple(v) not in RA]
    rows = FULL[name]["rows"]; gs = [x["g"] for x in rows]
    gm_r = sum(restricted(v, SB, gs, 1) for v in repsB[:1])
    single_pert = float(G["amp"](repsB[0], SB))
    out = []
    for k, row in enumerate(rows):
        out.append(dict(g=row["g"], g_m_restricted_one_rep=float(gm_r[k]), restricted_over_pert=float(gm_r[k] / (single_pert * row["g"] ** dB)),
                        full_over_pert=row["g_m_exact"] / row["g_m_pert"]))
    res[name] = dict(single_rep_C=single_pert, n_reps=len(repsB), rows=out)
    for o in out:
        print(f"{name} g/D={o['g']}: one-rep restricted/pert {o['restricted_over_pert']:.3f}; full/pert {o['full_over_pert']:.3f}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12776_vertex_restricted.json"), "w"), indent=1)
