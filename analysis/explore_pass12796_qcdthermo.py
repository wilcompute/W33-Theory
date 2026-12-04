r"""Pass 12796 (3): the colour thermometer evaluated on real lattice-QCD Polyakov loops.
Data: Hanada, Ohata, Shimada, Watanabe, arXiv:2310.01940 (WHOT-QCD 2+1 flavours, a ~ 0.07 fm, N_t x 32^3, BARE loops, unnormalised characters
chi_r = tr_r P, so chi_3 <= 3, chi_6 <= 6).  Values digitised from the vector paths of the arXiv source figures (Plot_char_*_Re_v4.pdf;
insets used for T <= 348 MeV; digitisation error << the plotted error bars).
Two readings of the code-sector loop amplitude (Pass 12796 loop rule C = |sum_v amp_v prod U_kk|):
  (a) frame locked to the holonomy eigenbasis (Polyakov gauge; Pass 12794 formula):  C_ann = |A0 + A1 (<chi_6> - <chi_3bar>)|;
  (b) generic frame (holonomy conjugation-random relative to the code frame): C_ann = |sum_r c_r <chi_r>|, c_r = Haar projection of
      f(U) = sum_v amp_v prod U_kk onto chi_r (computed by Monte Carlo; class-function ensemble rho(P) = sum_r <chi_r> chi_r).
usage: py -3 analysis/explore_pass12796_qcdthermo.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12792_torus.py"), encoding="utf-8").read().split("zd = np.array")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12792_torus.py"), "__name__": "t"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
CJ = G["CJ_terms"]; A0, A1 = 247 / 240, 245 / 240
T = [174, 199, 232, 279, 348, 464, 697]
DATA = {"fund": [0.000915, 0.004071, 0.015307, 0.04444, 0.122264, 0.33432, 0.875877],
        "adj": [-9.5e-05, 0.00051, 6.5e-05, 0.00086, 0.006522, 0.069884, 0.512731],
        "2sym": [0.000158, 8.6e-05, 0.000178, 0.000259, 0.001916, 0.03401, 0.284856],
        "3sym": [-0.000239, -4e-06, 0.000142, 6e-06, 0.000148, 0.013377, 0.044447]}
def chars(ev):
    p1, p2, p3 = ev.sum(-1), (ev ** 2).sum(-1), (ev ** 3).sum(-1)
    return {"1": np.ones_like(p1), "3": p1, "3b": p1.conj(), "8": abs(p1) ** 2 - 1, "6": (p1 ** 2 + p2) / 2, "6b": ((p1 ** 2 + p2) / 2).conj(),
            "10": (p1 ** 3 + 3 * p1 * p2 + 2 * p3) / 6, "10b": ((p1 ** 3 + 3 * p1 * p2 + 2 * p3) / 6).conj()}
rng = np.random.default_rng(5)
def haar(n):
    z = (rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3))) / np.sqrt(2); q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=1, axis2=2); q = q * (d / abs(d))[:, None, :]
    return q / (np.linalg.det(q) ** (1 / 3))[:, None, None]
N = 200000; U = haar(N); f = np.array([CJ(np.diagonal(u)) for u in U]); ch = chars(np.linalg.eigvals(U))
c = {r: complex((f * v.conj()).mean()) for r, v in ch.items()}
norm2 = float((abs(f) ** 2).mean()); cap = float(sum(abs(v) ** 2 for v in c.values()))
rows = []
for k, t in enumerate(T):
    x3, x8, x6, x10 = DATA["fund"][k], DATA["adj"][k], DATA["2sym"][k], DATA["3sym"][k]
    Ca = abs(A0 + A1 * (x6 - x3))
    ev = {"1": 1, "3": x3, "3b": x3, "8": x8, "6": x6, "6b": x6, "10": x10, "10b": x10}
    Cb = abs(sum(c[r] * ev[r] for r in c))
    rows.append(dict(T_MeV=t, chi3=x3, chi8=x8, chi6=x6, chi10=x10, C_locked=Ca, C_generic=Cb))
out = dict(source="arXiv:2310.01940 figs (bare loops)", c_r={r: [v.real, v.imag] for r, v in c.items()}, f_norm2=norm2, captured_by_reps_le_10=cap,
           caging_needs_chi3_minus_chi6=A0 / A1, rows=rows)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12796_qcdthermo.json"), "w"), indent=1)
print("c_r:", {r: round(v.real, 4) for r, v in c.items()}, " |f|^2 =", round(norm2, 4), " captured by r<=10:", round(cap, 4))
for r in rows: print(r["T_MeV"], "chi3 %.4f chi6 %.4f  C_locked %.3f  C_generic %.3f" % (r["chi3"], r["chi6"], r["C_locked"], r["C_generic"]))
