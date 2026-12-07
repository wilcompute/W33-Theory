r"""Pass 12798: the emergent fine-structure constant fixed by the link dimension (pure ring exchange, U = 0).
Theory (Pass 12797 truncation law + Debye-Waller refinement): a spin-S link amplitude ~ 1 - e^2/(2S^2) makes the plaquette term generate an
electric energy.  Both the induced electric term and the magnetic stiffness come from the same operator, so both carry the plaquette
expectation eta = <cos B prod f> = -E0/(2J) per plaquette:
    U_eff = 8 J eta / S^2,   K_eff = 2 J eta   =>   g^2 = sqrt(U_eff/K_eff) = 2/S  (eta cancels),   c = sqrt(U_eff K_eff) = 4 J eta / S.
So alpha = 1/(2 pi S) = 1/(pi (d - 1)) for link dimension d = 2S + 1, while the photon speed depends on eta.
Collects: g^2 from the transverse structure factor and from <e^2> (harmonic identity <e^2> g^2 = (1/3N) sum |k_hat| = 0.7954 at L = 6) for every
U = 0 run (integer S: explore_pass12793_jastrow_*, half-integer S: explore_pass12798_halfspin_*), and the directly measured photon speed
(explore_pass12795_omega_S*_U0.0_*) against 4 J eta / S.
usage: py -3 analysis/explore_pass12798_linkdim.py"""
import glob, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data"); J = 4.0
def cL(L):
    k = 2 * np.pi * np.arange(L) / L; kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    return float(np.sqrt(4 * (np.sin(kx / 2) ** 2 + np.sin(ky / 2) ** 2 + np.sin(kz / 2) ** 2)).sum() / (3 * L ** 3))
rows = []
files = glob.glob(os.path.join(D, "explore_pass12793_jastrow_S*_U0.0_*_V0.0*.json")) + glob.glob(os.path.join(D, "explore_pass12798_halfspin_S2_*_U0.0_*_V0.0_*.json"))
for p in sorted(files):
    r = json.load(open(p)); S = float(r["S"]); L = r["L"]; eta = -r["E0_per_plaq"] / (2 * J)
    rows.append(dict(file=os.path.basename(p), S=S, d=int(2 * S + 1), L=L, b=r["b"], E0=r["E0_per_plaq"], eta=eta, g2_ST=float(np.mean(r["g2_by_q"])),
                     g2_ST_err=float(np.mean(r["g2_err"]) / np.sqrt(len(r["g2_err"]))), g2_e2=cL(L) / r["e2_per_link"], law=2 / S, shape=r["shape"]))
sp = []
for p in sorted(glob.glob(os.path.join(D, "explore_pass12795_omega_S*_U0.0_*.json"))):
    r = json.load(open(p)); S = r["S"]; eta = -r["E0_per_plaq"] / (2 * J)
    sp.append(dict(file=os.path.basename(p), S=S, eta=eta, c_pred=4 * J * eta / S, c_naive=4 * J / S, c=[q["c"] for q in r["q"]], c_SMA=[q["c_SMA"] for q in r["q"]], g2=[q["g2"] for q in r["q"]]))
out = dict(coupling=rows, speed=sp, S_for_137=137.035999 / (2 * np.pi))
json.dump(out, open(os.path.join(D, "explore_pass12798_linkdim.json"), "w"), indent=1)
print(" S     d   b     eta    g2_ST          g2_e2   2/S     ratio  shape")
for r in sorted(rows, key=lambda r: (r["S"], r["b"])):
    print("%4.1f %3d %5.2f  %.3f  %.4f+-%.4f  %.4f  %.4f  %.3f  %s" % (r["S"], r["d"], r["b"], r["eta"], r["g2_ST"], r["g2_ST_err"], r["g2_e2"], r["law"], r["g2_ST"] / r["law"], np.round(r["shape"], 2).tolist()))
for s in sp: print("speed S=%d: eta %.3f  c_pred %.3f (naive %.1f)  c %s  c_SMA %s" % (s["S"], s["eta"], s["c_pred"], s["c_naive"], np.round(s["c"], 3).tolist(), np.round(s["c_SMA"], 3).tolist()))
