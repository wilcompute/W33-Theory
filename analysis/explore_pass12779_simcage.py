r"""Pass 12779 (1): simultaneous caging.  With Z3 link phases k the hopping coefficient becomes C(k) + D(k) g^2 + ..., where C is the leading
class sum and D the other track's fifth-order mixed matter-hopping coefficient (toe_20261201d_all_channel_mixed.json, per representative).
Pass 12778's patterns minimised C alone.  Exhaustive search over all 3^n Z3 patterns (vectorised; only k . sigma(v) mod 3 matters) for the
pattern minimising max_{g in G} |C + D g^2| / |C_0| over the operating window, then the exact two-block |J| (Peierls phases) for that pattern,
corrected by the mixed factor |C + D g^2| / |C|, and the resulting g_m/|J|.
usage: py -3 analysis/explore_pass12779_simcage.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace, code_8p6, GX, r, c = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "code_8p6", "GX", "r", "c"))
MIX = {x["name"]: x for x in json.load(open(os.path.join(ROOT, "data", "toe_20261201d_all_channel_mixed.json")))["results"]}
w = np.exp(2j * np.pi / 3); W3 = w ** np.arange(3)
gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]; GWIN = np.array([0.05, 0.1, 0.15, 0.2])
out = {}
for name, key, (SA, cc) in (("balanced", "balanced15", (np.vstack([GX, r]) % 3, c)), ("local8+6", "local_8p6", code_8p6())):
    M = MIX[name]; n = M["n"]
    SAm = np.array(M["SA"]) % 3
    assert {tuple(x) for x in rowspace(SAm)} == {tuple(x) for x in rowspace(SA % 3)}, "code mismatch with other track"
    Sig = []; Cv = []; Dv = []
    for row in M["rows"]:
        v = np.zeros(n, int); v[row["support"]] = row["values"]; Sig.append(np.where(v == 1, 1, np.where(v == 2, -1, 0))); Cv.append(row["C"]); Dv.append(row["mixed"])
    Sig = np.array(Sig); Cv = np.array(Cv); Dv = np.array(Dv); C0 = Cv.sum()
    sup = sorted(set(np.nonzero(np.abs(Sig).sum(0))[0])); m = len(sup)
    best = None; bestC = None
    for chunk in range(3 ** max(0, m - 10)):
        hi = np.array([(chunk // 3 ** j) % 3 for j in range(max(0, m - 10))], int)
        lo = np.indices([3] * min(10, m)).reshape(min(10, m), -1).T
        K = np.hstack([np.tile(hi, (lo.shape[0], 1)), lo]) if m > 10 else lo
        ph = W3[(K @ Sig[:, sup].T) % 3]                       # (P, reps)
        Ck = ph @ Cv; Dk = ph @ Dv
        obj = np.abs(Ck[:, None] + Dk[:, None] * GWIN[None, :] ** 2).max(1) / abs(C0)
        j = int(np.argmin(obj))
        if best is None or obj[j] < best[0]:
            kk = np.zeros(n, int); kk[sup] = K[j]; best = (float(obj[j]), kk, complex(Ck[j]), complex(Dk[j]))
        j2 = int(np.argmin(np.abs(Ck)))
        if bestC is None or abs(Ck[j2]) < bestC[0]:
            kk = np.zeros(n, int); kk[sup] = K[j2]; bestC = (float(abs(Ck[j2])), kk, complex(Ck[j2]), complex(Dk[j2]))
    SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    _, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
    res = dict(C0=float(C0), D0=float(Dv.sum()))
    for lab, (ob, kk, Ck, Dk) in (("C_only", bestC), ("simultaneous", best)):
        lj = levels_phase(SB, SA, [g / 2 for g in gs], vA, 2 * np.pi * kk / 3); J = 2 * np.abs(lj @ W3) / 3
        fac = np.array([abs(Ck + Dk * g * g) / abs(Ck) for g in gs])
        res[lab] = dict(k=kk.tolist(), C=abs(Ck), D=abs(Dk), objective=ob, J_sep=J.tolist(), mixed_factor=fac.tolist(),
                        ratio_sep=(gm / J).tolist(), ratio_with_mixed=(gm / (J * fac)).tolist())
        print(f"{name} [{lab}] |C| {abs(Ck):.4f} |D| {abs(Dk):.3f} max_window |C+Dg^2|/|C0| {ob:.4f}", flush=True)
        print("    ratio separate:   " + ", ".join(f"{g}:{x:.1f}" for g, x in zip(gs, gm / J)), flush=True)
        print("    ratio with mixed: " + ", ".join(f"{g}:{x:.1f}" for g, x in zip(gs, gm / (J * fac))), flush=True)
    out[name] = res
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_simcage.json"), "w"), indent=1)
