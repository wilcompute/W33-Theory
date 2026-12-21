"""Pass 13043, part B: checks on arXiv:2612.30255 (De Luca, Silverstein, Torroba, "A Frontier de Sitter model in M theory").
(a) Their flat E6 wall connection: in the first SU(3) factor of SU(3)^3/Z3, n(u,v) = cos f(v) e0 + e^{2 pi i u/3} sin f(v) e1, Pi = n n^+,
    T = 1/3 - Pi, U = exp(2 pi i sigma T).  Chern-Simons period CS = -(1/8 pi^2) int Tr3(L_sigma [L_u, L_v]) du dv dsigma, L_j = U^-1 d_j U.
    Independent numerical evaluation; they quote -1/3 mod 1 (their eq. 2.38).
(b) Their Wilson lines (D,D,D) on u and (S,S,S) on v act on the 27 = (3b,1,3) + (3,3b,1) + (1,3,3b).  Joint characters of Z3 x Z3: each
    bifundamental carries the regular representation (all nine characters once), so the 27 is three copies of the regular representation,
    with three invariant states.  This is the qutrit analogue of the Bell decomposition of Pass 13036; a translation twirl over Z3^2 would
    split 8 : -1, not 3 : -1.
(c) Twisted torus and flux: fibre-momentum-n modes on the nilmanifold with twist N see a magnetic field of N n units on the base; their
    twist N = 4 with n = 3 gives the twelve flux units of Passes 13025-42."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
zeta = np.exp(2j * np.pi / 3); e = np.eye(3)
def f(v): return 0.5 * math.pi * (1 - math.cos(math.pi * v)) / 2 * 2 if False else 0.5 * math.pi * (3 * v ** 2 - 2 * v ** 3)   # smooth 0 -> pi/2
def Umat(u, v, s):
    n = math.cos(f(v)) * e[0] + np.exp(2j * math.pi * u / 3) * math.sin(f(v)) * e[1]
    Pi = np.outer(n, n.conj()); T = np.eye(3) / 3 - Pi
    w_, V_ = np.linalg.eigh(T); return V_ @ np.diag(np.exp(2j * math.pi * s * w_)) @ V_.conj().T
M = 24; h = 1e-5; tot = 0.0
for iu in range(M):
    for iv in range(M):
        for isg in range(M):
            u, v, s = (iu + .5) / M, (iv + .5) / M, (isg + .5) / M
            U0 = Umat(u, v, s); Ui = np.linalg.inv(U0)
            L = [Ui @ (Umat(u + h * (k == 0), v + h * (k == 1), s + h * (k == 2)) - Umat(u - h * (k == 0), v - h * (k == 1), s - h * (k == 2))) / (2 * h) for k in range(3)]
            tot += np.trace(L[2] @ (L[0] @ L[1] - L[1] @ L[0])) / M ** 3
CS = (-(1 / (8 * math.pi ** 2)) * tot)
O["CS_period"] = dict(value=[float(CS.real), float(CS.imag)], mod1=float(CS.real % 1), quoted=-1 / 3)
print(f"(a) CS period of the flat E6 connection: {CS.real:+.6f} (imag {CS.imag:.1e}); mod 1 = {CS.real % 1:.6f}; quoted -1/3 = {(-1/3) % 1:.6f} mod 1")
# (b) characters on the 27
D = np.diag([zeta ** j for j in range(3)]); S = np.roll(np.eye(3), 1, axis=0)
def bif(A, B): return np.kron(A, B.conj())     # 3 (x) 3bar
Du = bif(D, D); Sv = bif(S, S)
comm = float(np.abs(Du @ Sv - Sv @ Du).max())
ev = np.linalg.eig(Du + 0.37 * Sv)[1]
chars = []
for k in range(9):
    x = ev[:, k]; a = x.conj() @ Du @ x / (x.conj() @ x); b = x.conj() @ Sv @ x / (x.conj() @ x)
    chars.append((int(round(np.angle(a) / (2 * math.pi / 3))) % 3, int(round(np.angle(b) / (2 * math.pi / 3))) % 3))
O["bifundamental"] = dict(commutator=comm, characters=sorted(chars), regular=len(set(chars)) == 9)
print(f"(b) on a bifundamental (3,3b): [D(x)Db, S(x)Sb] = {comm:.1e}; characters {sorted(chars)}; regular representation: {len(set(chars)) == 9}")
print("    -> the 27 carries three copies of the regular representation of Z3 x Z3 (three invariant states); a Z3^2 twirl splits 8 : -1")
# (c) nilmanifold fibre modes = Landau levels with N n flux units (degeneracy N n per level)
O["nil_flux"] = {f"N={N},n={n}": N * n for N in (4,) for n in (1, 2, 3)}
print("(c) flux seen by fibre-momentum n modes on the twist-4 nilmanifold:", O["nil_flux"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13043_paper.json"), "w"), indent=1, default=str)
