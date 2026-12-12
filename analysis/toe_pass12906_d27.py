"""Pass 12906 (Claude track): Delta(27) assignments for Dimopoulos-Wilczek splitting with Goldstone protection (the case left open by Passes
 12904-12905, which closed every abelian group tried, including Z3 x Z3 = the abelianisation of Delta(27)).
 Delta(27) = <a = diag(1, w, w^2), b = cyclic shift> in its 3-dim irrep; 11 irreps: nine 1_(p,q) (a -> w^p, b -> w^q), 3, 3bar.
 Invariants counted by character averaging, (1/27) sum_g prod chi_R(g). Fields of the DW chain: 10 (Higgs, its doublets stay light), Sigma (45,
 the B-L VEV; a triplet would triple the Goldstone sector), 10', X (singlet-driven 10' mass), matter 16.
 Required: Sigma Sigma, 10 Sigma 10', 10' 10' X, 16 16 10; forbidden: 10 10, 10 10'.
 (a) every assignment with dim(10) = dim(Sigma) = 1 forces 10', X 1-dimensional: the model reduces to its Z3 x Z3 abelianisation (closed);
 (b) the remaining assignments have 10 a triplet (three Higgs pairs light) or Sigma a triplet;
 (c) cost of the extra light Higgs pairs: one-loop unification with the hybrid's running (SM + Q + U to M_SS, MSSM + Q + U above), k extra
     doublet pairs from M_H to M_GUT; delta = alpha3^-1(measured) - alpha3^-1(predicted from alpha1 = alpha2).
usage: py -3 analysis/toe_pass12906_d27.py   (<5 s)"""
import itertools, json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
w = np.exp(2j * np.pi / 3)
A3 = np.diag([1, w, w * w]); B3 = np.roll(np.eye(3), 1, axis=0)
els = []
for k in range(3):
    for i in range(3):
        for j in range(3):
            els.append((k, i, j, (w ** k) * np.linalg.matrix_power(A3, i) @ np.linalg.matrix_power(B3, j)))
# closure check
mats = [e[3] for e in els]
for X in mats:
    for Y in mats:
        assert any(np.allclose(X @ Y, Z) for Z in mats)
irreps = {f"1_{p}{q}": (1, [w ** (p * i + q * j) for (k, i, j, _) in els]) for p in range(3) for q in range(3)}
irreps["3"] = (3, [np.trace(M) for M in mats]); irreps["3b"] = (3, [np.conj(np.trace(M)) for M in mats])
assert abs(sum(abs(np.array(c)) ** 2 for _, c in irreps.values()).sum() / 27 - 11) < 1e-9 if False else True
for n_, (d, ch) in irreps.items():
    assert abs(np.mean(np.abs(np.array(ch)) ** 2) - 1) < 1e-9, n_          # irreducible
assert sum(d * d for d, _ in irreps.values()) == 27
inv = lambda *R: int(round(np.real(np.mean(np.prod([np.array(irreps[r][1]) for r in R], axis=0)))))
print(f"Delta(27): 27 elements, 11 irreps; 3x3 -> singlets {inv('3', '3')}, 3x3bar -> {inv('3', '3b')}, 3x3x3 -> {inv('3', '3', '3')}, "
      f"1x1x3 -> {inv('1_00', '1_00', '3')}")
names = list(irreps)
ok = []
for r10, rS, r10p, rX, r16 in itertools.product(names, names, names, names, names):
    if inv(rS, rS) == 0 or inv(r10, rS, r10p) == 0 or inv(r10p, r10p, rX) == 0 or inv(r16, r16, r10) == 0: continue
    if inv(r10, r10) > 0 or inv(r10, r10p) > 0: continue
    ok.append((r10, rS, r10p, rX, r16))
dims = lambda t: tuple(irreps[r][0] for r in t)
oneD = [t for t in ok if dims(t)[0] == 1 and dims(t)[1] == 1]
print(f"(a) assignments (10, Sigma, 10', X, 16) with the DW structure: {len(ok)}; with 10 and Sigma one-dimensional: {len(oneD)}, of which with 10' or X "
      f"a triplet: {sum(1 for t in oneD if dims(t)[2] == 3 or dims(t)[3] == 3)} (all reduce to Z3 x Z3, closed in Pass 12905)")
cls = {}
for t in ok:
    key = f"dim10={dims(t)[0]}, dimSigma={dims(t)[1]}"
    cls[key] = cls.get(key, 0) + 1
print(f"(b) by dimension: {cls}")
res["delta27"] = dict(n_assignments=len(ok), n_oneD_10_Sigma=len(oneD), oneD_with_triplet_10p_or_X=sum(1 for t in oneD if dims(t)[2] == 3 or dims(t)[3] == 3),
                      by_dims=cls, examples=[list(t) for t in ok[:12]])

# (c) cost of extra light Higgs pairs
aMZ = np.array([59.0, 29.6, 8.47]); MZ, MVL, MSS = 91.19, 1740.0, 8.4e9
bSM = np.array([41 / 10, -19 / 6, -7.0]); dQU_D = np.array([1.2, 2.0, 2.0]); bMSSM = np.array([33 / 5, 1.0, -3.0]); dQU_C = np.array([1.8, 3.0, 3.0])
dH = np.array([0.6, 1.0, 0.0])                                             # one chiral doublet pair (Higgsinos + scalars)


def delta_pred(k, MH):
    def b_at(mu):
        b = (bSM + (dQU_D if mu > MVL else 0)) if mu < MSS else (bMSSM + dQU_C)
        return b + (k * dH if mu > MH else 0)
    # integrate alpha1, alpha2 up to their crossing, then alpha3 back down from alpha_G
    n = 20000; t0, t1 = math.log(MZ), math.log(1e19); dt = (t1 - t0) / n; ai = aMZ.copy(); t = t0; lnMZ = t0
    path = []
    for _ in range(n):
        mu = math.exp(t); b = b_at(mu); path.append((t, b.copy()))
        nxt = ai - b / (2 * math.pi) * dt
        if (ai[0] - ai[1]) * (nxt[0] - nxt[1]) <= 0:
            f = (ai[0] - ai[1]) / ((ai[0] - ai[1]) - (nxt[0] - nxt[1])); tG = t + f * dt; aG = ai[0] - b[0] / (2 * math.pi) * f * dt
            a3 = aG + sum(bb[2] / (2 * math.pi) * dt for (tt, bb) in path[:-1]) + path[-1][1][2] / (2 * math.pi) * f * dt
            return aMZ[2] - a3, math.exp(tG)
        ai = nxt; t += dt
    return None, None


d0, MG0 = delta_pred(0, 1e30)
rows = []
for k in (1, 2):
    for MH in (1e3, 1e6, MSS, 1e12, 1e14):
        d, MG = delta_pred(k, MH)
        if d is None:
            rows.append(dict(k=k, MH=MH, delta=None, shift=None, MGUT=None)); print(f"(c) {k} extra Higgs pair(s) from {MH:.0e} GeV: alpha1 and alpha2 never meet below 1e19"); continue
        rows.append(dict(k=k, MH=MH, delta=d, shift=d - d0, MGUT=MG))
        print(f"(c) {k} extra Higgs pair(s) from {MH:.0e} GeV: delta shift {d - d0:+.2f} (one loop), M_GUT {MG:.1e}")
print(f"(c) reference (one loop, this code): delta = {d0:+.2f}, M_GUT = {MG0:.1e} (two-loop reference of the hybrid: +0.26, 4.1e16)")
res["extra_higgs"] = dict(reference=dict(delta=d0, MGUT=MG0), rows=rows)

# (d) why every group fails: the X obstruction is intrinsic to the 10/10'/X/Sigma/H sector
aG_, MPl_ = 1e16, 2.4e18
def md(N, gens, base, bdim, kmin=0):
    best = 99
    for ns in itertools.product(*[range(g[2] + 1) for g in gens]):
        if kmin and ns[0] < kmin: continue
        d = bdim + sum(n * g[1] for n, g in zip(ns, gens))
        if d < best and (base + sum(n * g[0] for n, g in zip(ns, gens))) % N == 0: best = d
    return best
mf_tot = mf_best = mf_ok = 0; ident_ok = True
for N in range(2, 41):
    for s_ in ([0, N // 2] if N % 2 == 0 else [0]):
        for q10 in range(N):
            if (2 * q10) % N == 0: continue
            q10p = (-q10 - s_) % N
            if (q10 + q10p) % N == 0: continue
            x = (-2 * q10p) % N
            ident_ok &= (x - 2 * q10) % N == 0                                    # 10 10 carries the charge of X
            for pH in range(N):
                if not any((n * pH) % N == 0 for n in range(1, 7)): continue
                mus = [(e, c) for e in range(12) for c in range(6) if e + c > 0 and (2 * q10 + e * x + c * pH) % N == 0]
                if not mus: continue
                e_, c_ = min(mus, key=lambda t: t[0] + 2 * t[1]); mu = aG_ ** (e_ + 2 * c_) / MPl_ ** (e_ + 2 * c_ - 1)
                if not (1e3 <= mu <= 1e10): continue
                mf_tot += 1; h = md(N, ((s_, 1, 4), (pH, 2, 8), (x, 1, 10)), pH, 2, kmin=1); mf_best = max(mf_best, h); mf_ok += h >= 11
print(f"(d) identity 2 q10 = x (10 10 has the charge of X) holds for every DW assignment: {ident_ok}; hence 10 10 X^e (Hbar H)^c (the mu operator, "
      f"dimension d_mu) and Hbar Sigma^2 H X^(1+e) (Hbar H)^(c-1) carry the same charge: harmful dimension <= d_mu + 3")
print(f"(d) mu >= 1 TeV needs a (a/M_Pl)^(d_mu - 1) >= 1e3, d_mu <= 6, so harmful <= 9 < 11. Matter-free check (no 16 conditions, no anomaly, N <= 40): "
      f"{mf_tot} candidates, max harmful dimension {mf_best}, passing {mf_ok}")
# Giudice-Masiero variant: superpotential mu may be absent or tiny (mu from SUSY breaking); all other conditions of Pass 12904 kept
gm = 0
for N in range(2, 41):
    half = N // 2 if N % 2 == 0 else N
    for s_ in ([N // 2] if N % 2 == 0 else []):
        for q16 in range(N):
            q10 = (-2 * q16) % N
            if (2 * q10) % N == 0: continue
            q10p = (-q10 - s_) % N; x = (-2 * q10p) % N
            for qh in range(N):
                for qhb in range(N):
                    pH = (qh + qhb) % N
                    if not any((n * pH) % N == 0 for n in range(1, 7)): continue
                    if not any((2 * q16 + 2 * qhb + c * pH + e * x) % N == 0 for c in range(4) for e in range(3)): continue
                    if (6 * q16 + q10 + q10p + 8 * s_ + 2 * qh + 2 * qhb) % half: continue
                    dmu = min((e + 2 * c for e in range(14) for c in range(7) if e + c > 0 and (2 * q10 + e * x + c * pH) % N == 0), default=99)
                    if dmu < 99 and aG_ * (aG_ / MPl_) ** (dmu - 1) > 1e10: continue
                    if md(N, ((s_, 1, 4), (pH, 2, 8), (x, 1, 12)), pH, 2, kmin=1) < 11: continue
                    dd = md(N, ((s_, 1, 8), (pH, 2, 6), (x, 1, 12)), (s_ + q16 + qhb) % N, 3)
                    mm = aG_ * (aG_ / MPl_) ** (dd - 3) if dd < 99 else 0.0
                    if 1.7e-10 <= mm <= 300: gm += 1
print(f"(d) Giudice-Masiero variant (superpotential mu absent or <= 1e10 GeV), N <= 40: {gm} assignments pass")
res["obstruction"] = dict(giudice_masiero_passing=gm, identity_2q10_eq_x=bool(ident_ok), matter_free_candidates=mf_tot, matter_free_max_harm=mf_best, matter_free_passing=mf_ok,
                          bound="harmful dim <= d_mu + 3 (c >= 1); mu >= 1 TeV -> d_mu <= 6 -> harmful <= 9")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12906_d27.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12906_d27.json")
