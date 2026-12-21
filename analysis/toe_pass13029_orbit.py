"""Pass 13029, parts 4b and 1.
(4b) Neutral up partners at three points on an orbit of the clock translation (x -> x + 1/3 acts on the flux families as Q: phase
omega^a times a gauge factor).  Coupling C[a,c] = psi_a(z0 + c/3); after a discrete Fourier transform of the partners it must be
diagonal (aligned), with profile |psi_a(z0)|.  A translation-invariant (circulant) Hermitian partner mass is diagonal in the same basis.
Search z0 with |psi_0| = |psi_1| (the fit needs the first two up couplings proportional to the down ones within ~3%, Pass 13022) and
all |psi_a| nonzero.
(1) Composite partners: a 45 meson of a family-flux triplet of 10s.  Under G162, S^2 V and Lambda^2 V: which characters times V*?"""
import itertools, json, math, os
import numpy as np
def theta_modes(p, tau, a1, at, N, K=7):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
from toe_pass13023_clifford import invariants, w
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); O = {}
tau = np.exp(2j * np.pi / 3); A1, AT = .5, .5
def psi(p): return theta_modes(np.array(p), tau, A1, AT, 3)
F = np.array([[w ** (-n * c) for c in range(3)] for n in range(3)]) / np.sqrt(3)
def aligned_check(z0):
    C = np.array([psi((z0[0] + c / 3, z0[1])) for c in range(3)]).T          # C[a, c]
    kappa = (C[0, 1] / C[0, 0])                                               # site-to-site factor for a = 0 (includes gauge phase)
    Cr = C @ np.diag([kappa ** (-c) for c in range(3)])                      # rephase partners site by site
    Cf = Cr @ F.T * np.sqrt(3) / 3                                            # discrete Fourier over sites
    best = min(np.abs(Cf[:, list(pm)] - np.diag(np.diag(Cf[:, list(pm)]))).max() / np.abs(Cf).max() for pm in itertools.permutations(range(3)))
    return best, np.abs(psi(z0))
off, prof = aligned_check((0.13, 0.37)); O["generic_point"] = dict(offdiag=float(off), profile=prof.tolist()); print("(4b) generic z0: off-diagonal after DFT", f"{off:.1e}", "profile", np.round(prof, 4))
# search z0 with |psi_0| = |psi_1| and min |psi| not small
best = None
for x in np.linspace(0, 1, 121):
    for y in np.linspace(0, 1, 121):
        p = np.abs(psi((x, y))); m = p.max()
        r = abs(p[0] - p[1]) / m
        if p.min() / m > .2 and (best is None or r < best[0]): best = (r, (x, y), p / m)
O["equal_first_two"] = dict(mismatch=float(best[0]), z0=[float(t) for t in best[1]], profile=best[2].tolist(), offdiag=float(aligned_check(best[1])[0]))
print("(4b) z0 with |psi0| = |psi1|:", O["equal_first_two"])
# circulant mass diagonal in the Fourier basis
s0, s1 = 1.0, .4 * np.exp(.7j); Mc = np.array([[s0, s1, np.conj(s1)], [np.conj(s1), s0, s1], [s1, np.conj(s1), s0]])
Mf = F @ Mc @ F.conj().T; O["circulant_offdiag_in_Fourier"] = float(np.abs(Mf - np.diag(np.diag(Mf))).max()); print("(4b) Hermitian circulant mass in Fourier basis, off-diagonal:", f"{O['circulant_offdiag_in_Fourier']:.1e}", " eigen", np.round(np.diag(Mf).real, 4))
# (1) composite: invariants of V x V x V x chi (S^2 or Lambda^2 in the first two slots) -> multiplicity of V* x chibar in S^2 V and Lambda^2 V
res = {}
for chiD in (1, w, w * w):
    for chiR in (1, -1):
        null = invariants([("t",), ("t",), ("t",), ("u", 1, chiR)] if chiD == 1 else [("t",), ("t",), ("t",), ("u", 1, chiR)])
        # include chiD by hand: rebuild with D character on the singlet
        from toe_pass13023_clifford import P, Q, R, D
        A = []
        for gi, g in enumerate((P, Q, R, D)):
            G3 = np.kron(np.kron(g, g), g); ph = {2: chiR, 3: chiD}.get(gi, 1)
            A.append(G3 * ph - np.eye(27))
        _, s, vh = np.linalg.svd(np.vstack(A)); nul = vh[np.sum(s > 1e-9):].reshape(-1, 3, 3, 3)
        Ssym = np.array([((T + T.transpose(1, 0, 2)) / 2).ravel() for T in nul]) if len(nul) else np.zeros((0, 27))
        Sant = np.array([((T - T.transpose(1, 0, 2)) / 2).ravel() for T in nul]) if len(nul) else np.zeros((0, 27))
        rk = lambda M: int(np.linalg.matrix_rank(M, 1e-9)) if len(M) else 0
        res[f"chi(D)={np.round(chiD, 3)}, chi(R)={chiR}"] = dict(in_S2=rk(Ssym), in_Lambda2=rk(Sant))
O["composite_multiplicities"] = {k: v for k, v in res.items()}
for k, v in res.items():
    if v["in_S2"] or v["in_Lambda2"]: print("(1)", k, v)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13029_orbit.json"), "w"), indent=1, default=str)
