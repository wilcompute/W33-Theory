r"""Pass 12821b -- Sakharov induced Newton constant from the explicit 3-generation Z3 heterotic spectrum.
Heat-kernel a1 coefficients (Euclidean, per field, common proper-time cutoff):
   real scalar (1/6 - xi), Weyl fermion +1/6 (Grassmann sign), gauge vector incl. FP ghosts -2/3.
   => chiral multiplet: 2(1/6 - xi) + 1/6 ;  vector multiplet: -2/3 + 1/6 = -1/2.
1/G_ind = Lambda^2/(2 pi) * Sigma,  Sigma = sum of coefficients (parallel packet normalisation, gr-qc/0204062).
Required cutoff:  Lambda = 4 pi Mbar_P / sqrt(Sigma)   (1/G = 8 pi Mbar_P^2).  Compared with M_s and the link scale.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
N_V = len(g) + 16
N_chi = 3 * len(u) + sum(len(s0) + 3 * len(s1) for s0, s1 in tw.values())
Mbar = 2.435e18
res = dict(N_vector_multiplets=int(N_V), N_chiral_multiplets=int(N_chi), rows={})
for xi in (0.0, 1 / 6):
    Sig = N_chi * (2 * (1 / 6 - xi) + 1 / 6) + N_V * (-0.5)
    Lam = 4 * np.pi * Mbar / np.sqrt(Sig) if Sig > 0 else None
    res["rows"][f"xi={xi:.4f}"] = dict(Sigma=float(Sig), Lambda_GeV=float(Lam) if Lam else None,
                                       log10_Lambda=float(np.log10(Lam)) if Lam else None)
res["compare"] = dict(log10_M_s=17.43, log10_link_scale=float(np.log10(1.9e17)), log10_mu_star=16.01)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12821_sakharov.json"), "w"), indent=1)
