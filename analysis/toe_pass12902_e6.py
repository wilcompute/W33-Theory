"""Pass 12902 (Claude track), E6 650 + 78 part.
 (e) ERRATUM to Pass 12901: the hypercharge Dynkin weights of the SU(2)-singlet colour triplets of the 27 (D, u^c, d^c/D^c) were a factor 3
     too small (1/15, 4/15, 1/15 instead of 1/5, 4/5, 1/5; each singular value of a 27 block is a whole SM multiplet).  This only affects the
     '+27 pair' variants; the 650 + 78 numbers (universality-checked) stand.  Recomputed here, with a universality check of the 27 weights.
 (2) Proton decay at the 650 + 78 vacua: physical masses of the X (3,2)_{-5/6} and X' (3,2)_{1/6} vector multiplets after the
     alpha1 = alpha2 scale fit (M12 = 4.1e16), tau(p -> e+ pi0) with the Pass 12717 formula, for all 23 vacua and the 3 survivors.
 (3) Matter-27 exotics: per generation a D + D^c pair at M_D and a doublet pair (H_u, H_d-like) at M_H (a full 5 + 5bar, universal when
     M_D = M_H).  The ratio R = M_D / M_H (same in all three generations, geometric mean at M_X) that cancels each vacuum's delta.
usage: py -3 analysis/toe_pass12902_e6.py   (~15 min; reproduces Pass 12706's vacua)"""
import json, math, os, time
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
t0 = time.time()
src = open(os.path.join(HERE, "toe_pass12901_e6.py"), encoding="utf-8").read().split("light = [(o, z) for o, z in rows1")[0]
G = {"__file__": os.path.join(HERE, "toe_pass12901_e6.py"), "__name__": "p12901"}
exec(src, G)
spectrum, RSM, blocks, BL, opx, opa, n6, N, coord, Eb, rows1, P = (G[k] for k in "spectrum RSM blocks BL opx opa n6 N coord Eb rows1 P".split())
res = {}
print(f"reproduced {len(rows1)} Q+U-only vacua ({time.time() - t0:.0f} s)", flush=True)
assert len(rows1) == 25

GG = math.sqrt(4 * math.pi / 23.16); M12 = 4.1e16; aGinv = 23.16; DELTA0 = 0.26
C3op = sum((RSM[k] / 2) @ (RSM[k] / 2) for k in range(8)); C2op = sum((RSM[8 + k] / 2) @ (RSM[8 + k] / 2) for k in range(3)); Y2op = RSM[11] @ RSM[11]
# whole-SM-multiplet Dynkin weights (s1, s2, s3) = (3/5 dim Y^2, dim3 T2, dim2 T3)
SMW = lambda d3, d2, y: (0.6 * d3 * d2 * y * y, d3 * (0.5 if d2 == 2 else 0.0), d2 * (0.5 if d3 == 3 else 0.0))
S27 = {"Q": SMW(3, 2, 1 / 6), "D": SMW(3, 1, -1 / 3), "u^c": SMW(3, 1, -2 / 3), "d^c/D^c": SMW(3, 1, 1 / 3), "L/Hd": SMW(1, 2, -1 / 2),
       "Hu": SMW(1, 2, 1 / 2), "e^c": SMW(1, 1, 1), "nu^c/S": SMW(1, 1, 0)}
S27_old = {"D": (1 / 15, 0, 1 / 2), "u^c": (4 / 15, 0, 1 / 2), "d^c/D^c": (1 / 15, 0, 1 / 2)}
mult = {k: len(v) for k, v in BL.items()}
tot27 = sum(mult[k] * np.array(S27[k]) for k in S27)
print(f"(e) 27 content with corrected weights: total index {np.round(tot27, 6)} (expected (3,3,3)); old weights give s1 = "
      f"{tot27[0] - sum(mult[k] * (S27[k][0] - S27_old[k][0]) for k in S27_old):.4f}")
assert np.allclose(tot27, 3)


def sidx(V):
    return np.stack([np.real(np.einsum("ik,ij,jk->k", V.conj(), Y2op, V)) * 3 / 5, np.real(np.einsum("ik,ij,jk->k", V.conj(), C2op, V)) / 3,
                     np.real(np.einsum("ik,ij,jk->k", V.conj(), C3op, V)) / 8], axis=1)


def heavy(z, p, with27, weights=S27, gs=1.0):
    a, U, zm, Gs = spectrum(z, p); X0 = opx(z[:n6]); A0 = opa(z[n6:])
    ms, bs, kind = list(a[~zm]), list(sidx(U[:, ~zm])), ["chi"] * int((~zm).sum())
    D = np.array([np.concatenate([coord(T @ X0 - X0 @ T, 0, 650), coord(T @ A0 - A0 @ T, 650, N)]) for T in Eb]).T * math.sqrt(3)
    gram = 2 * (GG * gs) ** 2 * np.real(D.conj().T @ D); mu2, W = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    Rad = [r[650:, 650:] for r in RSM]; Vg = W[:, hv]
    yv = np.real(np.einsum("ik,ij,jk->k", Vg, Rad[11] @ Rad[11], Vg))
    c3v = np.real(np.einsum("ik,ij,jk->k", Vg, sum((Rad[k] / 2) @ (Rad[k] / 2) for k in range(8)), Vg))
    c2v = np.real(np.einsum("ik,ij,jk->k", Vg, sum((Rad[8 + k] / 2) @ (Rad[8 + k] / 2) for k in range(3)), Vg))
    sv_ = np.stack([yv * 3 / 5, c2v / 3, c3v / 8], axis=1)
    ms += list(np.sqrt(mu2[hv])); bs += list(-2 * sv_)
    kind += ["X" if (abs(y - 25 / 36) < 1e-5 and abs(c3 - 4 / 3) < 1e-5 and abs(c2 - .75) < 1e-5) else
             "Xp" if (abs(y - 1 / 36) < 1e-5 and abs(c3 - 4 / 3) < 1e-5 and abs(c2 - .75) < 1e-5) else "V" for y, c3, c2 in zip(yv, c3v, c2v)]
    if with27:
        BX, BA = blocks(opx(z[:n6])), blocks(opa(z[n6:]))
        Am = np.array([[1, BA["Q"][0, 0]], [1, BA["u^c"][0, 0]]]); M, e = np.linalg.solve(Am, -np.array([BX["Q"][0, 0], BX["u^c"][0, 0]]))
        for k_, v in BL.items():
            if k_ in ("Q", "u^c"): continue
            for sval in np.linalg.svd(M * np.eye(len(v)) + BX[k_] + e * BA[k_], compute_uv=False):
                ms.append(abs(sval)); bs.append(2 * np.array(weights[k_])); kind.append("27")
    return np.array(ms), np.array(bs), np.array(kind)


def fit(ms, bs):
    L = np.log(ms); tot = bs.sum(0)
    lns = -((bs[:, 0] - bs[:, 1]) @ L) / (tot[0] - tot[1])
    Dl = (bs * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    return float(Dl[2] - Dl[0]), M12 * np.exp(L + lns), float(Dl[0] - Dl[1])


EXO = [(np.array(SMW(3, 1, -1 / 3)) * 2), (np.array(SMW(1, 2, 1 / 2)) * 2)]          # D + D^c pair, doublet pair (per generation)
rows = []
for o, z in rows1:
    if o["gap"] < 1e-4: continue
    p = P[o["trial"]]
    ms, bs, kd = heavy(z, p, False); sh, Mph, chk = fit(ms, bs)
    ms1, bs1, _ = heavy(z, p, True); sh1, _, _ = fit(ms1, bs1)
    msO, bsO, _ = heavy(z, p, True, weights={**S27, **S27_old}); shO, _, _ = fit(msO, bsO)
    MX = Mph[kd == "X"]; MXp = Mph[kd == "Xp"]
    Meff = (np.mean(1 / MX ** 2)) ** -0.5; tau = 1.6e34 * (Meff / 1e16) ** 4 * (aGinv / 25) ** 2
    lnX = math.log(Meff / M12)                                                       # exotics' geometric mean at M_X (relative to the fit scale)

    def with_exotics(lnR):
        # add 3 generations: D pairs at M_X * R^(1/2), doublet pairs at M_X / R^(1/2), in the units of ms (rescale by the fit)
        scale = ms[0] / Mph[0]
        mD = Meff * math.exp(lnR / 2) * scale; mH = Meff * math.exp(-lnR / 2) * scale
        m2 = np.concatenate([ms, [mD] * 3, [mH] * 3]); b2 = np.vstack([bs, [EXO[0]] * 3, [EXO[1]] * 3])
        return DELTA0 + fit(m2, b2)[0]
    d_at = {str(R): with_exotics(math.log(R)) for R in (0.01, 0.1, 1.0, 10.0, 100.0)}
    try:
        lnR0 = brentq(with_exotics, math.log(1e-8), math.log(1e8)); R0 = math.exp(lnR0)
    except ValueError:
        R0 = None
    rows.append(dict(trial=o["trial"], unbroken=o["unbroken"], shift=sh, delta=DELTA0 + sh, delta_with27_corrected=DELTA0 + sh1,
                     delta_with27_old_weights=DELTA0 + shO, MX=float(MX.min()), MXp=float(MXp.min()) if len(MXp) else None, MX_eff=float(Meff),
                     tau_p=float(tau), n_X=int(len(MX)), n_Xp=int(len(MXp)), delta_vs_R=d_at, R_cancel=R0))
    print(f"set {o['trial']} dim {o['unbroken']}: delta {DELTA0 + sh:+.2f} (+27 pair corrected {DELTA0 + sh1:+.2f}, old {DELTA0 + shO:+.2f}); "
          f"M_X = {Meff:.2e} ({len(MX)} states), M_X' min {rows[-1]['MXp'] or 0:.2e}; tau = {tau:.1e} yr; R = M_D/M_H cancelling delta: "
          f"{'none' if R0 is None else '%.2e' % R0}", flush=True)
d = np.array([r["delta"] for r in rows]); d1 = np.array([r["delta_with27_corrected"] for r in rows]); tp = np.array([r["tau_p"] for r in rows])
surv = [r for r in rows if abs(r["delta"]) < 0.5]
print(f"(e) delta with the corrected 27-pair weights: |delta| < 0.5 in {np.mean(np.abs(d1) < 0.5):.0%} (650+78 alone {np.mean(np.abs(d) < 0.5):.0%}); "
      f"max change from the erratum {max(abs(r['delta_with27_corrected'] - r['delta_with27_old_weights']) for r in rows):.2f}")
print(f"(2) tau over 23 vacua: median {np.median(tp):.1e}, range {tp.min():.1e} to {tp.max():.1e}; survivors (|delta| < 0.5): "
      f"{['%.1e' % r['tau_p'] for r in surv]}")
Rs = np.array([r["R_cancel"] for r in rows if r["R_cancel"]])
print(f"(3) R = M_D/M_H that cancels delta: found for {len(Rs)}/23; median {np.median(Rs):.1e}, range {Rs.min():.1e} to {Rs.max():.1e}; "
      f"within a factor 10 of 1: {np.mean((Rs > 0.1) & (Rs < 10)):.0%}")
res = dict(erratum_12901=dict(old=S27_old, corrected={k: S27[k] for k in S27_old},
                              frac_ok_with27_corrected=float(np.mean(np.abs(d1) < 0.5)), frac_ok_650_78=float(np.mean(np.abs(d) < 0.5))),
           rows=rows, survivors=[dict(trial=r["trial"], delta=r["delta"], tau_p=r["tau_p"], MX=r["MX_eff"]) for r in surv],
           tau_summary=dict(median=float(np.median(tp)), min=float(tp.min()), max=float(tp.max())),
           exotics=dict(n_found=int(len(Rs)), R_median=float(np.median(Rs)), R_min=float(Rs.min()), R_max=float(Rs.max()),
                        frac_within_10=float(np.mean((Rs > 0.1) & (Rs < 10)))),
           meta=dict(M12=M12, delta0=DELTA0, g_G=GG, note="one-loop SUSY thresholds; tau from the (3,2)_{-5/6} vectors only (Pass 12717 formula, "
                                                          "factor 10 hadronic); exotics: three identical generations, geometric mean at M_X"))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12902_e6.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12902_e6.json ({time.time() - t0:.0f} s)")
