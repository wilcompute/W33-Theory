"""Pass 12903 (Claude track), SO(10) part: the pseudo-Goldstone hybrid beyond Pass 12902's one-loop scan.
 Re-uses Pass 12902's model and code (exec of toe_pass12902_so10.py up to its section (a)): SO(10) 45 + 54 Sigma sector, 16 + 16bar
 H sector with an SU(5)-singlet VEV, 33 massive vector multiplets, Q + U uneaten.
 (1) Two-loop leading-log running across the heavy spectrum (estimate):
       d alpha_a^-1 / d ln mu gets -(1/8 pi^2) sum_b B_ab alpha_b on top of -b_a/2 pi; per heavy chiral state
       B_ab = 2 S_a C(G_a) delta_ab + 4 <C_a C_b>/dim G_a  (Martin-Vaughn SUSY two-loop, no Yukawa part),
       S_a = <C_a>/dim G_a, C(G) = (0, 2, 3), C_1 = 3/5 Y^2, dim G = (1, 3, 8); massive vector multiplets are given
       c_V times the chiral form, c_V = -2 (as at one loop: vector -3, eaten chiral +1) and varied over {-6, +2} as a systematic.
       alpha_b ~ alpha_G between the heavy thresholds; the scale is re-fitted with alpha1 = alpha2 including the two-loop piece.
       The heavy-sector Yukawa part (couplings l, k of O(1)) is not included: quoted as an open systematic.
 (2) Coupling-prior sensitivity: the 12902 prior plus two alternatives (all |couplings| log-uniform with random signs; all O(1)).
 (3) All dimension-6 gauge channels with both X (3,2)_{-5/6} and X' (3,2)_{1/6} exchange, from the operator coefficients of
       Nath and Fileviez Perez, hep-ph/0601023 eqs. (20)-(32), with trivial fermion mixing except CKM (V_1..V_4 = 1, V_EN = 1):
       c(e^c, d) = k1^2 (1 + |Vud|^2), c(e, d^c) = k1^2 + k2^2 |Vud|^2, c(nu_e, d, d^c) = Vud (k1^2 + k2^2),
       c(nu_e, s, d^c) = k1^2 Vus, c(nu_mu, d, s^c) = k1^2 Vud, c(e, s^c) = k2^2 Vus Vud, c(e^c, s) = k1^2 Vus Vud.
       Absolute normalisation: the Pass 12717 formula for e+ pi0 with k2 = 0; other channels by width ratios
       (chiral Lagrangian D = 0.81, F = 0.44, m_B = 1.15 GeV; factor ~2-10 hadronic uncertainty, larger for kaon modes).
 (4) Evidence factor for the threshold: F(sigma) = < exp(-delta^2 / 2 sigma^2) * [all Super-K limits satisfied] > over the prior.
usage: py -3 analysis/toe_pass12903_so10.py   (~5 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "toe_pass12902_so10.py"), encoding="utf-8").read()
src = src[:src.index("# ---- (a) Pass 12717 point")]
src = src.replace("res = {}", "res = {}  # (12902 head)")
G0 = {"__file__": os.path.join(HERE, "toe_pass12902_so10.py"), "__name__": "p12902"}
exec(compile(src, "toe_pass12902_so10_head", "exec"), G0)
T0 = time.time(); res = {}
np_ = np
A45, Cas, C99, CV, GH, GG, M12, aGinv, DELTA0 = (G0[k] for k in ("A45", "Cas", "C99", "CV", "GH", "GG", "M12", "aGinv", "DELTA0"))
vacuum, hessian, comm, sidx, S54 = G0["vacuum"], G0["hessian"], G0["comm"], G0["sidx"], G0["S54"]
aG = 1 / aGinv
DIMG = np.array([1.0, 3.0, 8.0]); CG = np.array([0.0, 2.0, 3.0])


def casops(C):
    ops = [C["Y2"] * 3 / 5, C["C2"], C["C3"]]
    return ops, [[ops[a] @ ops[b] for b in range(3)] for a in range(3)]


OPS99, PROD99 = casops(C99); OPSV, PRODV = casops(CV)


def Bmat(V, ops, prods):
    """per-state two-loop matrices B_ab (n x 3 x 3) for orthonormal state vectors V (columns)"""
    S = np.stack([np.einsum("ik,ij,jk->k", V, ops[a], V) / DIMG[a] for a in range(3)], 1)
    P = np.stack([np.stack([np.einsum("ik,ij,jk->k", V, prods[a][b], V) for b in range(3)], 1) for a in range(3)], 1)
    B = 4 * P / DIMG[None, :, None]
    for a in range(3): B[:, a, a] += 2 * S[:, a] * CG[a]
    return B


VUD, VUS, MP, MK, MB, DD, FF = 0.9737, 0.2245, 0.9383, 0.4937, 1.15, 0.81, 0.44
LIM = {"e+pi0": 2.4e34, "n->e+pi-": 5.3e33, "nubar pi+": 3.5e32, "nubar K+": 5.9e33, "K0 e+": 1.0e33}
HK = {"e+pi0": 1.0e35, "nubar K+": 3.2e34}


def channels(MXe, MXpe):
    """lifetimes (yr) for the five channels; k ~ 1/M (common g cancels in ratios); e+pi0 normalised to Pass 12717 at k2 = 0"""
    k1, k2 = (1e16 / MXe) ** 2, ((1e16 / MXpe) ** 2 if MXpe else 0.0)
    br0 = 1 + (1 + VUD ** 2) ** 2                                   # SU(5)-like bracket (k1 = 1)
    br = (k1 + VUD ** 2 * k2) ** 2 + (k1 * (1 + VUD ** 2)) ** 2
    tau_e = 1.6e34 * (aGinv / 25) ** 2 * br0 / br
    pref_pi = MP / (16 * math.pi) * (1 + DD + FF) ** 2
    G_e = pref_pi * br
    G_pinu = MP / (8 * math.pi) * (1 + DD + FF) ** 2 * VUD ** 2 * (k1 + k2) ** 2
    kin = (MP ** 2 - MK ** 2) ** 2 / (8 * math.pi * MP ** 3)
    G_Knu = kin * (((2 * MP / (3 * MB)) * DD * VUD * k1) ** 2 + ((1 + MP / (3 * MB) * (DD + 3 * FF)) * VUS * k1) ** 2)
    G_K0e = kin * (1 + MP / MB * (DD - FF)) ** 2 * (VUS * VUD) ** 2 * (k1 ** 2 + k2 ** 2)
    return {"e+pi0": tau_e, "n->e+pi-": tau_e / 2, "nubar pi+": tau_e * G_e / G_pinu, "nubar K+": tau_e * G_e / G_Knu,
            "K0 e+": tau_e * G_e / G_K0e}


def thr2(m, mu, lam, kap, r, cVs=(-2.0, -6.0, 2.0)):
    v = vacuum(m, mu, lam, kap)
    if v is None: return None
    S0, P0, a = v
    H, gn = hessian(S0, P0, m, mu, lam, kap)
    ev, U = np.linalg.eigh(H); av = np.abs(ev); zm = av < 1e-8 * av.max()
    D = np.array([np.concatenate([np.einsum("aij,ij->a", A45, comm(T, S0)), np.einsum("aij,ij->a", S54, comm(T, P0))]) for T in A45]).T
    gram = 2 * GG ** 2 * (D.T @ D + (r * a) ** 2 * GH)
    mu2, W = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    if zm.sum() != 30 or gn > 1e-8 or hv.sum() != 33: return None
    sc, svv = sidx(U[:, ~zm], C99), sidx(W[:, hv], CV)
    ms = np.concatenate([av[~zm], np.sqrt(mu2[hv])]); L = np.log(ms)
    b1 = np.vstack([sc, -2 * svv])                                         # one-loop per state
    Bc, Bv = Bmat(U[:, ~zm], OPS99, PROD99), Bmat(W[:, hv], OPSV, PRODV)
    out = dict(zero_modes=int(zm.sum()), n_vec=int(hv.sum()))
    for cV in cVs:
        B2 = np.concatenate([Bc, cV * Bv]).sum(2) * aG / (4 * math.pi)      # per state, row a = sum_b B_ab alpha_b/(4 pi) (alpha_b ~ alpha_G)
        bt = b1 + B2 if cV is not None else b1
        lns = -((bt[:, 0] - bt[:, 1]) @ L) / (bt[:, 0] - bt[:, 1]).sum()
        Dl = (bt * (L + lns)[:, None]).sum(0) / (2 * math.pi)
        out[f"delta2_cV{cV:+.0f}"] = DELTA0 + float(Dl[2] - Dl[0])
    lns = -((b1[:, 0] - b1[:, 1]) @ L) / (b1[:, 0] - b1[:, 1]).sum()
    Dl = (b1 * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    out["delta1"] = DELTA0 + float(Dl[2] - Dl[0])
    Mphys = M12 * np.exp(L + lns); Mv = Mphys[int((~zm).sum()):]
    yv = np.einsum("ik,ij,jk->k", W[:, hv], CV["Y2"], W[:, hv]); c3v = np.einsum("ik,ij,jk->k", W[:, hv], CV["C3"], W[:, hv])
    MX = Mv[np.abs(yv - 25 / 36) < 1e-6]; MXp = Mv[(np.abs(yv - 1 / 36) < 1e-6) & (np.abs(c3v - 4 / 3) < 1e-6)]
    eff = lambda M: (np.sum(1 / M ** 2) / len(M)) ** -0.5
    out["MXeff"] = float(eff(MX)); out["MXpeff"] = float(eff(MXp)) if len(MXp) else None
    out["tau"] = channels(out["MXeff"], out["MXpeff"])
    out["tau_e_Xonly"] = 1.6e34 * (out["MXeff"] / 1e16) ** 4 * (aGinv / 25) ** 2
    return out


def scan(prior, n, seed):
    rng = np.random.default_rng(seed); rows = []
    while len(rows) < n:
        if prior == "p12902":
            lam = math.exp(rng.uniform(math.log(0.1), math.log(3))); mu = rng.uniform(-3, 3); kap = rng.uniform(-3, 3)
        elif prior == "loguniform_signed":
            lam, mu, kap = (math.exp(rng.uniform(math.log(0.1), math.log(3))) * (rng.choice([-1, 1]) if i else 1) for i in range(3))
        elif prior == "order_one":
            lam, mu, kap = (rng.uniform(0.5, 2) * (rng.choice([-1, 1]) if i else 1) for i in range(3))
        r = math.exp(rng.uniform(math.log(0.03), math.log(30)))
        o = thr2(1.0, mu, lam, kap, r)
        if o is None: continue
        o.update(lam=lam, mu=mu, kap=kap, r=r); rows.append(o)
    return rows


# ---- control: same seed and prior as Pass 12902 must reproduce its one-loop fraction
ref = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_so10.json")))
rows = scan("p12902", 3000, 12902)
d1 = np.array([o["delta1"] for o in rows])
f1 = float(np.mean(np.abs(d1) < 0.5))
print(f"(control) 12902 prior/seed: one-loop |delta|<0.5 = {f1:.4f} (Pass 12902: {ref['scan']['frac_abs_delta_lt_0p5']:.4f}); "
      f"first-row delta {rows[0]['delta1']:+.6f} vs {ref['scan']['rows'][0]['delta']:+.6f}")
assert abs(f1 - ref["scan"]["frac_abs_delta_lt_0p5"]) < 1e-9 and abs(rows[0]["delta1"] - ref["scan"]["rows"][0]["delta"]) < 1e-9

# ---- (1) two-loop
two = {}
for cV in (-2.0, -6.0, 2.0):
    d2 = np.array([o[f"delta2_cV{cV:+.0f}"] for o in rows]); dd = d2 - d1
    two[f"cV{cV:+.0f}"] = dict(frac_lt_0p5=float(np.mean(np.abs(d2) < 0.5)), shift_median=float(np.median(dd)),
                               shift_p05=float(np.percentile(dd, 5)), shift_p95=float(np.percentile(dd, 95)), shift_absmax=float(np.max(np.abs(dd))))
    print(f"(1) two-loop (vector coefficient {cV:+.0f}): delta shift median {np.median(dd):+.3f}, 90% range {np.percentile(dd, 5):+.3f} to "
          f"{np.percentile(dd, 95):+.3f}, max |shift| {np.max(np.abs(dd)):.3f}; |delta|<0.5 in {np.mean(np.abs(d2) < 0.5):.1%} (one loop {f1:.1%})")
res["two_loop"] = dict(one_loop_frac=f1, by_vector_coefficient=two,
                       note="leading-log two-loop gauge running across the heavy spectrum, alpha_b ~ alpha_G; heavy-sector Yukawa part not included")

# ---- (3) channels
tau = {c: np.array([o["tau"][c] for o in rows]) for c in LIM}
okd = np.abs(np.array([o["delta2_cV-2"] for o in rows])) < 0.5
allowed = np.all([tau[c] > LIM[c] for c in LIM], axis=0)
ratio_e = np.array([o["tau"]["e+pi0"] / o["tau_e_Xonly"] for o in rows])
mxr = np.array([o["MXpeff"] / o["MXeff"] for o in rows])
print(f"(3) M_X'/M_X: median {np.median(mxr):.2f}, 5-95% {np.percentile(mxr, 5):.2f}-{np.percentile(mxr, 95):.2f}; "
      f"X' lowers tau(e+pi0) by median x{np.median(ratio_e):.2f} (min x{ratio_e.min():.2f})")
chan = {}
for c in LIM:
    t = tau[c]
    chan[c] = dict(limit=LIM[c], frac_excluded=float(np.mean(t < LIM[c])), min_with_unification=float(t[okd].min()),
                   median=float(np.median(t)), frac_excluded_among_unifying=float(np.mean(t[okd] < LIM[c])))
    if c in HK: chan[c]["frac_unifying_inside_HK"] = float(np.mean(t[okd] < HK[c]))
    print(f"(3) {c:10s}: limit {LIM[c]:.1e}; excluded {np.mean(t < LIM[c]):.1%} of all, {np.mean(t[okd] < LIM[c]):.1%} of unifying; "
          f"min tau among unifying {t[okd].min():.1e} yr" + (f"; unifying inside Hyper-K reach {HK[c]:.1e}: {np.mean(t[okd] < HK[c]):.1%}" if c in HK else ""))
rat = {c: float(np.median(tau[c] / tau["e+pi0"])) for c in LIM}
print(f"(3) median lifetime ratios to e+pi0: { {c: round(v, 2) for c, v in rat.items()} }")
res["channels"] = dict(by_channel=chan, median_ratio_to_epi0=rat, MXp_over_MX_median=float(np.median(mxr)),
                       epi0_X_prime_factor_median=float(np.median(ratio_e)), epi0_X_prime_factor_min=float(ratio_e.min()),
                       frac_all_limits_ok=float(np.mean(allowed)), frac_unifying_and_allowed=float(np.mean(okd & allowed)),
                       sources=dict(formulas="hep-ph/0601023 eqs. 20-32", epi0="SK 2020 (arXiv:2010.16098)", nupi="SK arXiv:2510.26232",
                                    Knu="SK arXiv:1408.1195", nepi="SK arXiv:1705.07221", K0e="SK 2012"))
print(f"(3) all five Super-K limits satisfied: {np.mean(allowed):.1%}; unifying (two-loop, |delta|<0.5) and allowed: {np.mean(okd & allowed):.1%}")

# ---- (4) evidence factor
EV = {}
for sig in (0.2, 0.3, 0.5):
    for lab, dd in (("one_loop", d1), ("two_loop", np.array([o["delta2_cV-2"] for o in rows]))):
        EV[f"{lab}_sigma{sig}"] = float(np.mean(np.exp(-dd ** 2 / (2 * sig ** 2)) * allowed))
print(f"(4) evidence factor F(sigma) = <exp(-delta^2/2sigma^2) x allowed>: { {k: round(v, 3) for k, v in EV.items()} }")
res["evidence_factor"] = EV

# ---- (2) prior sensitivity
PR = {"p12902": dict(frac_one_loop=f1, frac_two_loop=float(np.mean(okd)), n=len(rows), F_sigma0p3=EV["two_loop_sigma0.3"])}
for pr in ("loguniform_signed", "order_one"):
    rr = scan(pr, 1500, 12903)
    a1 = np.array([o["delta1"] for o in rr]); a2 = np.array([o["delta2_cV-2"] for o in rr])
    al = np.all([np.array([o["tau"][c] for o in rr]) > LIM[c] for c in LIM], axis=0)
    PR[pr] = dict(n=len(rr), frac_one_loop=float(np.mean(np.abs(a1) < 0.5)), frac_two_loop=float(np.mean(np.abs(a2) < 0.5)),
                  delta_median=float(np.median(a2)), F_sigma0p3=float(np.mean(np.exp(-a2 ** 2 / 0.18) * al)),
                  tau_e_min_unifying=float(np.array([o["tau"]["e+pi0"] for o in rr])[np.abs(a2) < 0.5].min()))
    print(f"(2) prior {pr}: |delta|<0.5 one loop {PR[pr]['frac_one_loop']:.1%}, two loop {PR[pr]['frac_two_loop']:.1%}; median delta "
          f"{PR[pr]['delta_median']:+.2f}; F(0.3) {PR[pr]['F_sigma0p3']:.3f}; min tau(e+pi0) among unifying {PR[pr]['tau_e_min_unifying']:.1e}")
res["prior_sensitivity"] = PR
res["meta"] = dict(seed=12902, n=len(rows), alpha_G_inv=aGinv, limits=LIM, hyperK=HK,
                   hadronic=dict(D=DD, F=FF, m_B=MB, Vud=VUD, Vus=VUS, note="chiral-Lagrangian ratios; lattice form factors differ by O(1) per channel"))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12903_so10.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12903_so10.json ({time.time() - T0:.0f} s)")
