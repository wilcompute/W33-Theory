r"""Pass 12783 (4, 3): (A) confinement = colour filtering.  For each SM code, average the leading hopping class sum C_J(U) over a confining
colour background -- Haar-random SU(3) colour holonomy acting on each representative through its colour weight (Monte Carlo over the Cartan
torus, which is exact for weight characters) -- and compare with the gauge-neutral core; also evaluate at the centre-symmetric holonomy
diag(1, omega, omega^2), where tr_fund = tr_{Lambda^2} = 0.
(B) Minimal left-right completion with v_R ~ 4e14 GeV: one-loop SM running to v_R, matching 1/alpha_Y = 1/alpha_R + (2/3)/alpha_{B-L}
(B-L normalised in SO(10) GUT units, alpha_R = alpha_L at v_R), then minimal LR running (bidoublet, Delta_L + Delta_R triplets) and the
scale where alpha_3 = alpha_L, with the mismatch of alpha_{B-L} there.  Also scan v_R for exact one-loop three-way unification.
usage: py -3 analysis/explore_pass12783_confinement_lr.py"""
import json, os, io, contextlib, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}
# ---------- (A) ----------
src = open(os.path.join(HERE, "explore_pass12779_families.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12779_families.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, code_8p6, GX, r, c, amp, q = (G[k] for k in ("nullspace_mod", "rowspace", "code_8p6", "GX", "r", "c", "amp", "q"))
rng = np.random.default_rng(12783); A = {}
for name, (SA, cc) in (("original", (GX % 3, c)), ("balanced15", (np.vstack([GX, r]) % 3, c)), ("local_8p6", code_8p6())):
    SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    cA = [v for v in lA if (v != 0).sum() == dA and int(vB @ v) % 3 == 1]
    a = np.array([float(amp(v, SA, scale=2)) for v in cA])
    W = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0))[:15] @ q[:, 2:] for v in cA])     # colour weights (2 Cartans)
    ang = rng.uniform(0, 2 * np.pi, (200000, W.shape[1]))
    avg = (a[None, :] * np.exp(1j * ang @ W.T)).sum(1).mean()
    neutral = float(a[np.abs(W).sum(1) < 1e-9].sum())
    # centre-symmetric holonomy: colour phases from the Cartan basis used in the code labels (best colour holonomy found in Pass 12779)
    best = None
    for k1 in range(3):
        for k2 in range(3):
            val = abs((a * np.exp(2j * np.pi / 3 * (W @ np.array([k1, k2])))).sum())
            if best is None or val < best[0]: best = (val, (k1, k2))
    A[name] = dict(C_nophase=float(a.sum()), haar_average=float(abs(avg)), neutral_core=neutral, centre_symmetric=best[0], centre_symmetric_cartan=best[1])
    print(f"(A) {name}: C_J {a.sum():.4f} -> confining (Haar) average {abs(avg):.4f}; neutral core {neutral:.4f}; centre-symmetric holonomy {best[0]:.4f}", flush=True)
out["confinement_filtering"] = A
# ---------- (B) ----------
MZ = 91.1876; aem_inv = 127.95; s2w = 0.23122; a3 = 0.1179
a1_inv = (3 / 5) * aem_inv * (1 - s2w); a2_inv = aem_inv * s2w; a3_inv = 1 / a3        # GUT-normalised alpha_1
bSM = np.array([41 / 10, -19 / 6, -7])
# minimal LR (GUT-normalised B-L): b for (B-L, 2L, 2R, 3) with one bidoublet, Delta_L(1,3,1,2), Delta_R(1,1,3,2): standard values
bLR = np.array([11 / 2 * 1.0, -3.0, -3.0, -7.0])
def run(inv0, b, t): return inv0 - b / (2 * math.pi) * t
res = []
for vR in np.logspace(9, 16, 141):
    t1 = math.log(vR / MZ)
    i1, i2, i3 = run(np.array([a1_inv, a2_inv, a3_inv]), bSM, t1)
    # matching: alpha_Y^-1 (non-GUT) = (5/3) i1 ; 1/alpha_Y = 1/alpha_R + (2/3)*1/alpha_BL(GUT-normalised: Y = T3R + sqrt(2/3) * X_BL)
    aY_inv = (5 / 3) * i1; aR_inv = i2; aBL_inv = (aY_inv - aR_inv) / (2 / 3)
    if aBL_inv <= 0: continue
    inv = np.array([aBL_inv, i2, i2, i3])
    # scale where alpha_3 meets alpha_L
    dt = (inv[1] - inv[3]) / ((bLR[1] - bLR[3]) / (2 * math.pi))
    if dt <= 0: continue
    MU = vR * math.exp(dt); invU = run(inv, bLR, dt)
    res.append(dict(v_R=float(vR), M_U=float(MU), alpha_U_inv=float(invU[1]), BL_mismatch=float(invU[0] - invU[1])))
best = min(res, key=lambda x: abs(x["BL_mismatch"]))
at4 = min(res, key=lambda x: abs(math.log(x["v_R"] / 4e14)))
out["left_right"] = dict(note="one-loop, minimal LR (bidoublet + Delta_L + Delta_R), GUT-normalised B-L, threshold-free", scan=res, best_unification=best, at_vR_4e14=at4)
print(f"(B) v_R = {at4['v_R']:.2e}: alpha_3 = alpha_L at M_U = {at4['M_U']:.2e} GeV, 1/alpha_U = {at4['alpha_U_inv']:.2f}, B-L mismatch {at4['BL_mismatch']:+.2f}", flush=True)
print(f"    exact one-loop three-way unification at v_R = {best['v_R']:.2e}, M_U = {best['M_U']:.2e} (mismatch {best['BL_mismatch']:+.3f})", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12783_confinement_lr.json"), "w"), indent=1)
