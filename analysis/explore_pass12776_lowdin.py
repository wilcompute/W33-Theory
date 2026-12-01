r"""Pass 12776 (4): why the Pass 12775 population transfer peaks near 0.5 -- exact effective Hamiltonian of the flat manifold.
Golay vertices (J = 1/1035.7 K), h/K = 0.3, 2x2 torus unitary gauge (531441 states).  P = all flat configurations (243), Q = rest.
Brillouin-Wigner / Loewdin: H_eff(E) = H_PP - B^T (H_QQ - E)^(-1) B, B = Q H P, solved by block CG (H_QQ - E is gapped by ~6K); linearised
in E and solved as a generalized eigenproblem -> exact flat-band spectrum.  For the transfer pair (f_a, f_b): tunnelling t_ab, detuning
eps = H_aa - H_bb, the two-level transfer amplitude 4t^2/(4t^2 + eps^2), and the full 243-state prediction of max P_b; the exact pair
splitting vs the Pass 12774 off-diagonal-only value 1.5e-3.  Then a detuning-compensating single-qutrit phase lambda * [link value pattern]
(free on hardware) that restores full transfer, and the gate count at the resulting frequency.
usage: py -3 analysis/explore_pass12776_lowdin.py"""
import json, math, os, io, contextlib, time
import numpy as np
from scipy.linalg import eigh, eig, expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("XX = np.array")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, digits, cand, NL, dim, Xsum, flat = (G[k] for k in ("plaq", "link", "digits", "cand", "NL", "dim", "Xsum", "flat"))
JG = 1 / 1035.72241183; h = 0.3
Pidx = np.where(flat)[0]; nP = len(Pidx); isP = np.zeros(dim, bool); isP[Pidx] = True
a = int(cand[0]); b = next(int(c) for c in cand[1:] if ((digits[:, c] - digits[:, a]) % 3 != 0).sum() == 4)
ia, ib = int(np.where(Pidx == a)[0][0]), int(np.where(Pidx == b)[0][0])
mult = [int(np.where(Pidx == c)[0][0]) for c in cand]


def heff(diag, E):
    Hx = lambda Y: diag[:, None] * Y - h * (Xsum @ Y)
    B = np.zeros((dim, nP)); B[Pidx, np.arange(nP)] = 1; B = Hx(B); B[isP] = 0
    def A(Y):
        Y = Y.copy(); Y[isP] = 0; Z = Hx(Y); Z[isP] = 0; return Z - E * Y
    out = np.zeros((nP, nP))
    for s in range(0, nP, 27):
        Bc = B[:, s:s + 27]; X = np.zeros_like(Bc); R = Bc.copy(); Pd = R.copy(); rr = (R * R).sum(0)
        for it in range(400):
            AP = A(Pd); al = rr / (Pd * AP).sum(0); X += al * Pd; R -= al * AP; rn = (R * R).sum(0)
            if np.sqrt(rn.max()) < 1e-12:
                break
            Pd = R + (rn / rr) * Pd; rr = rn
        out[:, s:s + 27] = B.T @ X
    return np.diag(diag[Pidx]) - out


def spectrum(diag):
    E0 = float(diag[cand[0]]) - h * h / 3 * 4      # rough second-order position of the multiplet
    H0 = heff(diag, E0); H1 = heff(diag, E0 + 0.01); D = (H1 - H0) / 0.01
    H0 = (H0 + H0.T) / 2; D = (D + D.T) / 2
    w, v = eig(H0 - E0 * D, np.eye(nP) - D)
    o = np.argsort(w.real); w, v = w.real[o], v.real[:, o]
    v /= np.linalg.norm(v, axis=0)
    Hstar = H0 + (np.mean(w[[i for i in range(nP) if np.abs(v[mult, i]).max() > 0.2]]) - E0) * D
    return w, v, (Hstar + Hstar.T) / 2


t0 = time.time()
diag = -2 * plaq - 2 * JG * link
w, v, Hs = spectrum(diag)
memb = [i for i in range(nP) if (v[mult, i] ** 2).sum() > 0.5]
pair = sorted(range(nP), key=lambda i: -(v[ia, i] ** 2))[:2]
t_ab = float(Hs[ia, ib]); eps = float(Hs[ia, ia] - Hs[ib, ib])
two_level_A = 4 * t_ab ** 2 / (4 * t_ab ** 2 + eps ** 2)
ts = np.linspace(0, 4 * math.pi / max(abs(2 * t_ab), 1e-12), 4000)
ew, ev = eigh(Hs); ca = ev[ia]; cb = ev[ib]
Pb = np.abs((cb * ca)[None, :] @ np.exp(-1j * np.outer(ew, ts))) ** 2
row = dict(t_ab=t_ab, eps=eps, two_level_amplitude=two_level_A, rabi_frequency=math.sqrt(4 * t_ab ** 2 + eps ** 2),
           max_Pb_243=float(Pb.max()), multiplet_energies_rel=[float(x - w[memb].min()) for x in sorted(w[memb])],
           pair_weight_on_a=[float(v[ia, i] ** 2) for i in pair], pair_splitting=float(abs(w[pair[0]] - w[pair[1]])),
           a_couplings_top=sorted([(float(abs(Hs[ia, j])), int(j)) for j in range(nP) if j != ia], reverse=True)[:5],
           diag_a=float(Hs[ia, ia]), diag_b=float(Hs[ib, ib]))
print(f"Loewdin ({time.time()-t0:.0f}s): t_ab {t_ab:.4e}, eps {eps:.4e}, 2-level amplitude {two_level_A:.3f}, Rabi {row['rabi_frequency']:.4e}; "
      f"243-state max P_b {Pb.max():.3f}; multiplet rel energies {np.round(row['multiplet_energies_rel'], 6).tolist()}", flush=True)
print(f"  strongest couplings of f_a: {row['a_couplings_top']}  (b = {ib})", flush=True)
out = dict(h=h, J=JG, n_flat=nP, a=digits[:, a].tolist(), b=digits[:, b].tolist(), bare=row)
np.save(os.path.join(ROOT, "data", "explore_pass12776_heff.npy"), Hs)
out["a_partners"] = [dict(j=int(j), coupling=float(Hs[ia, j]), detuning=float(Hs[j, j] - Hs[ia, ia]), config=digits[:, Pidx[j]].tolist())
                     for j in range(nP) if j != ia and abs(Hs[ia, j]) > 1e-5]
print("partners of f_a:", [(d["j"], round(d["coupling"], 7), round(d["detuning"], 6)) for d in out["a_partners"]], flush=True)
# pair isolation: see explore_pass12776_isolate.py (reads the saved H_eff)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12776_lowdin.json"), "w"), indent=1)
