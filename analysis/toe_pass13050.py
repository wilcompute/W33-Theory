"""Pass 13050.
(1) Partner 10s without extra families.  With an SU(2) x U(1) bundle on K3, E8 > E7 > E6 x U(1)'; 6D hypers come in 27_q' with q' in
    {+-1 (from 56), +-2 (from 133)}; the 78 has q' = 0.  On the T^2 with fluxes (M_psi, M'), a 27_q' hyper gives 16, 10, 1 indices
    (1 + q'M', -2 + q'M', 4 + q'M') M_psi-units (sign convention of Pass 13049), and the 78 gives 3 M_psi sixteens.  Tabulate.
(2) Rotation charges of the twelve-flux triplets.  Eigenphases of the 120-degree rotation U on the K = +3 triplet and on A, B, C (units of
    2 pi / 3, relative to the first eigenvalue on +3).  For a Dirac mass between triplets V and W the entry (i, j) has charge
    q_V(i) - q_W(j) mod 3; near tau = omega an entry of charge c is suppressed by u^min(c, 3-c)... we take u^c with c in {0,1,2} (the
    holomorphic expansion).  For each pair (V, W) draw O(1) random coefficients and compute singular values at u = 2e-3: which pairs give a
    three-level hierarchy, and what step ratio kappa?
(3) Gaugino condensation in the hidden E6' (SU(3) bundle with k = 18 gives n27' = 6): b = 3 * 12 - 6 * 3 = 18 (index normalisation
    C(adj) = 12, T(27) = 3); Lambda = M_s exp(-8 pi^2 / (b g^2)); compare Lambda^6 / M_P^2 with the Casimir term ~ H0 M_c^4 / (16 pi^2)."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
tab = {}
for qp in (1, -1, 2, -2):
    for Mp in (1, -1):
        tab[f"q'={qp},M'={Mp}"] = dict(n16=1 + qp * Mp, n10=-2 + qp * Mp, n1=4 + qp * Mp)
O["indices_per_27"] = tab; O["families_from_78"] = 3
print("(1) per 27_q' hyper (M_psi = 1):", {k: (v['n16'], v['n10'], v['n1']) for k, v in tab.items()}, "; the 78 gives 3 families")
# (2) rotation charges
src = open(os.path.join(ROOT, "analysis", "toe_pass13038.py"), encoding="utf-8").read().split("# (2) supersymmetric")[0].replace("for mult in (1, 2, 3):", "for mult in ():")
ns = {"__file__": os.path.join(ROOT, "analysis", "toe_pass13038.py")}; exec(compile(src, "p13038", "exec"), ns)
U, E3, blocks, labels = ns["U"], ns["E3"], ns["blocks"], ns["labels"]
subs = {"plus3": E3}; j = 0
for lab, B in zip(labels, blocks):
    if lab == "A": subs["A"] = B
    else: subs["B" if j == 0 else "C"] = B; j += 1
ref = None; charges = {}; bases = {}
for name, B in subs.items():
    ev, vec = np.linalg.eig(B.conj().T @ U @ B)
    if ref is None: ref = ev[0]
    q = [int(round(np.angle(e / ref) / (2 * np.pi / 3))) % 3 for e in ev]
    resid = [abs(np.angle(e / ref) / (2 * np.pi / 3) - round(np.angle(e / ref) / (2 * np.pi / 3))) for e in ev]
    charges[name] = dict(charges=sorted(q), max_residual=float(max(resid)))
print("(2) rotation charges (mod 3) of the triplets:", {k: v["charges"] for k, v in charges.items()}, " residuals", {k: round(v["max_residual"], 6) for k, v in charges.items()})
O["triplet_charges"] = charges
rng = np.random.default_rng(5); u = 2e-3; res = {}
for v in subs:
    for w in subs:
        qv, qw = charges[v]["charges"], charges[w]["charges"]
        ks = []; svs = []
        for _ in range(400):
            Cf = np.exp(rng.normal(0, .5, (3, 3))) * np.exp(2j * np.pi * rng.random((3, 3)))
            M = np.array([[Cf[i, k] * u ** ((qv[i] - qw[k]) % 3) for k in range(3)] for i in range(3)])
            s = np.sort(np.linalg.svd(M, compute_uv=False))[::-1]
            st = [math.log(s[0] / s[1]), math.log(s[1] / s[2])]; svs.append(st); ks.append(st[1] / st[0] if st[0] > 1e-9 else np.inf)
        st = np.median(np.array(svs), axis=0); kk = np.array(ks); finite = kk[np.isfinite(kk)]
        res[f"{v}-{w}"] = dict(median_steps=st.tolist(), frac_kappa_in_band=float(np.mean((finite > 0.959) & (finite < 0.987))) if len(finite) else 0.0,
                               median_kappa=float(np.median(finite)) if len(finite) else None)
good = {k: v for k, v in res.items() if v["median_steps"][0] > 3 and v["median_steps"][1] > 3}
O["dirac_patterns"] = res; O["hierarchical_pairs"] = list(good)
for k, v in res.items():
    if k in good or k.startswith("plus3"):
        print(f"(2) {k:12s}: median log steps {np.round(v['median_steps'], 2)}, median kappa {v['median_kappa']}, P(kappa in data band) {v['frac_kappa_in_band']:.3f}")
print("(2) pairs giving a three-level hierarchy at u = 2e-3:", list(good))
# (3) gaugino condensation
gc = {}
for inv_a in (25, 40):
    g2 = 4 * math.pi / inv_a; Ms = 5.27e17 * math.sqrt(g2); b = 18
    Lam = Ms * math.exp(-8 * math.pi ** 2 / (b * g2)); Vgc = Lam ** 6 / (2.4e18) ** 2
    Vcas = 142 * (Ms / 2) ** 4 / (16 * math.pi ** 2)
    gc[str(inv_a)] = dict(Lambda=Lam, V_gc=Vgc, V_casimir=Vcas, ratio=Vgc / Vcas)
O["gaugino_condensation"] = gc
print("(3) gaugino condensation vs Casimir:", {k: (f"{v['Lambda']:.1e}", f"{v['ratio']:.1e}") for k, v in gc.items()})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13050.json"), "w"), indent=1, default=str)
